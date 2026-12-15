"""Load the raw Argo profile files into PostgreSQL.

Usage:  python -m db.ingest

Every profile is kept, including short ones and ones with no good pressure;
they are only marked. Rerunning gives the same rows: a file whose checksum is
unchanged is skipped, and a changed file is replaced inside one transaction.
This module reads the NetCDF files itself and does not use eval/reference.py.
"""
import hashlib
import json
import sys
import uuid
from datetime import datetime, timedelta
from pathlib import Path

import netCDF4
import numpy as np

from db.connection import OWNER_URL, ROOT, connect

RAW_DIR = ROOT / "views" / "data" / "raw"
SCHEMA = Path(__file__).resolve().with_name("schema.sql")
SHORT_BELOW = 10  # a profile with fewer levels than this is short
EPOCH = datetime(1950, 1, 1)
GOOD = ("1", "2")
MODES = ("R", "A", "D")
CHUNK = 1500  # level rows per INSERT statement

# (column prefix, NetCDF variable) in table order
FIELDS = [("pres_raw", "PRES"), ("pres_adj", "PRES_ADJUSTED"),
          ("temp_raw", "TEMP"), ("temp_adj", "TEMP_ADJUSTED"),
          ("psal_raw", "PSAL"), ("psal_adj", "PSAL_ADJUSTED")]
LEVEL_COLUMNS = ["profile_id", "level_idx"] + [
    c for prefix, _ in FIELDS for c in (prefix, prefix + "_qc")]


def sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def _flags(var):
    """QC flags as an array of one-character strings; blank becomes ''."""
    raw = np.ma.filled(var[:], b" ")
    return np.char.strip(np.char.decode(raw.astype("S1"), "ascii"))


def _numbers(var):
    return np.ma.filled(var[:].astype("float64"), np.nan)


def _none_if_nan(value):
    return None if np.isnan(value) else float(value)


def read_file(path):
    """Return (profiles, rejected). Each profile dict carries its level rows."""
    float_id = path.name.replace("_prof.nc", "")
    profiles, rejected = [], []
    with netCDF4.Dataset(path) as ds:
        count = ds.dimensions["N_PROF"].size
        cycles = ds["CYCLE_NUMBER"][:]
        modes = _flags(ds["DATA_MODE"])
        juld, juld_qc = _numbers(ds["JULD"]), _flags(ds["JULD_QC"])
        lat, lon = _numbers(ds["LATITUDE"]), _numbers(ds["LONGITUDE"])
        position_qc = _flags(ds["POSITION_QC"])
        values = {p: _numbers(ds[v]) for p, v in FIELDS}
        qcs = {p: _flags(ds[v + "_QC"]) for p, v in FIELDS}

        for i in range(count):
            if np.ma.is_masked(cycles[i]):
                rejected.append({"profile_idx": i, "reason": "missing cycle number"})
                continue
            if modes[i] not in MODES:
                rejected.append({"profile_idx": i, "reason": f"data mode {modes[i]!r}"})
                continue

            mode = str(modes[i])
            used = "pres_raw" if mode == "R" else "pres_adj"
            levels = []
            for j in range(values["pres_raw"].shape[1]):
                row = [(None if np.isnan(values[p][i, j]) else float(values[p][i, j]),
                        qcs[p][i, j] or None) for p, _ in FIELDS]
                if any(v is not None or q is not None for v, q in row):
                    levels.append((j, row))

            good_pressure = any(
                qcs[used][i, j] in GOOD and not np.isnan(values[used][i, j])
                for j, _ in levels)
            when = None
            if not np.isnan(juld[i]):
                when = EPOCH + timedelta(seconds=round(float(juld[i]) * 86400))
            profiles.append({
                "float_id": float_id, "profile_idx": i, "cycle": int(cycles[i]),
                "data_mode": mode, "juld": when, "juld_qc": juld_qc[i] or None,
                "latitude": _none_if_nan(lat[i]), "longitude": _none_if_nan(lon[i]),
                "position_qc": position_qc[i] or None,
                "n_levels": len(levels), "is_short": len(levels) < SHORT_BELOW,
                "has_no_good_pressure": not good_pressure,
                "levels": levels,
            })
    return profiles, rejected


def _insert_profile(cur, source_file, p):
    cur.execute(
        "INSERT INTO profiles (float_id, source_file, profile_idx, cycle, data_mode,"
        " juld, juld_qc, latitude, longitude, position_qc, n_levels, is_short,"
        " has_no_good_pressure) VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)"
        " RETURNING profile_id",
        (p["float_id"], source_file, p["profile_idx"], p["cycle"], p["data_mode"],
         p["juld"], p["juld_qc"], p["latitude"], p["longitude"], p["position_qc"],
         p["n_levels"], p["is_short"], p["has_no_good_pressure"]))
    return cur.fetchone()[0]


def _insert_levels(cur, rows):
    one = "(" + ",".join(["%s"] * len(LEVEL_COLUMNS)) + ")"
    for start in range(0, len(rows), CHUNK):
        chunk = rows[start:start + CHUNK]
        cur.execute(
            f"INSERT INTO levels ({','.join(LEVEL_COLUMNS)}) VALUES "
            + ",".join([one] * len(chunk)),
            [x for row in chunk for x in row])


def _already_loaded(cur, name, digest):
    cur.execute(
        "SELECT sha256, profiles_loaded, levels_loaded FROM ingest_runs"
        " WHERE source_file = %s AND status IN ('loaded', 'unchanged')"
        " ORDER BY started_at DESC LIMIT 1", (name,))
    last = cur.fetchone()
    if not last or last[0] != digest:
        return None
    cur.execute("SELECT count(*), coalesce(sum(n_levels), 0) FROM profiles"
                " WHERE source_file = %s", (name,))
    now = cur.fetchone()
    return last if (now[0], now[1]) == (last[1], last[2]) else None


def _record(cur, run_id, name, digest, status, profiles, levels, rejected):
    cur.execute(
        "INSERT INTO ingest_runs (run_id, source_file, sha256, status,"
        " profiles_loaded, levels_loaded, rows_rejected, rejected)"
        " VALUES (%s,%s,%s,%s,%s,%s,%s,%s)",
        (run_id, name, digest, status, profiles, levels, len(rejected),
         json.dumps(rejected)))


def ingest_file(conn, path, run_id):
    name, digest = path.name, sha256(path)
    cur = conn.cursor()
    try:
        if (last := _already_loaded(cur, name, digest)):
            _record(cur, run_id, name, digest, "unchanged", last[1], last[2], [])
            conn.commit()
            return "unchanged", last[1], last[2]

        profiles, rejected = read_file(path)
        cur.execute("DELETE FROM profiles WHERE source_file = %s", (name,))
        level_rows = []
        for p in profiles:
            profile_id = _insert_profile(cur, name, p)
            for j, row in p["levels"]:
                level_rows.append([profile_id, j] + [x for pair in row for x in pair])
        _insert_levels(cur, level_rows)
        _record(cur, run_id, name, digest, "loaded", len(profiles), len(level_rows), rejected)
        conn.commit()
        return "loaded", len(profiles), len(level_rows)
    except Exception as error:
        conn.rollback()
        _record(cur, run_id, name, digest, "failed", 0, 0, [{"error": repr(error)}])
        conn.commit()
        raise


def apply_schema(conn):
    cur = conn.cursor()
    cur.execute(SCHEMA.read_text(encoding="utf-8"))
    conn.commit()


def main():
    conn = connect(OWNER_URL)
    apply_schema(conn)
    run_id = str(uuid.uuid4())
    files = sorted(RAW_DIR.glob("*_prof.nc"))
    total = [0, 0]
    for path in files:
        status, n_profiles, n_levels = ingest_file(conn, path, run_id)
        total[0] += n_profiles
        total[1] += n_levels
        print(f"{path.name}: {status}, {n_profiles} profiles, {n_levels} levels")
    print(f"{len(files)} files, {total[0]} profiles, {total[1]} levels")
    conn.close()


if __name__ == "__main__":
    sys.exit(main())
