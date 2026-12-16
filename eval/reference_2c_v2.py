"""
Add reference values to eval/router_fresh_mixed_2c_v2.jsonl, from the raw NetCDF files.

The keys written by the question author are not changed; only "reference" and
"method" are added. Position and date use QC flags 1 and 2, as in eval/reference.py,
unless a method says otherwise. Prints ids and values only.

Usage:  python eval/reference_2c_v2.py
"""
import json
from pathlib import Path

import numpy as np
import pandas as pd
import xarray as xr

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "views" / "data" / "raw"
FILE = ROOT / "eval" / "router_fresh_mixed_2c_v2.jsonl"
GOOD = (b"1", b"2")


def load(float_id):
    with xr.open_dataset(RAW / f"{float_id}_prof.nc") as ds:
        return ds.load()


def good_date(ds):
    return np.isin(ds["JULD_QC"].values, GOOD) & ~np.isnat(ds["JULD"].values)


def modes(ds):
    return np.array([m.decode() for m in ds["DATA_MODE"].values])


def mode_counts():
    m = modes(load("2900226"))
    return ({k: int((m == k).sum()) for k in "RAD"},
            "float 2900226: number of profiles with DATA_MODE R, A and D")


def flag4_share():
    ds = load("1902669")
    present = ~np.isnan(ds["PSAL"].values)
    bad = present & (ds["PSAL_QC"].values == b"4")
    return (round(100 * bad.sum() / present.sum(), 3),
            "float 1902669: percent of non-fill raw PSAL values whose PSAL_QC is 4")


def profile_grade():
    ds = load("1902670")
    i = int(np.flatnonzero(ds["CYCLE_NUMBER"].values == 10)[0])
    qc = ds["TEMP_QC"].values[i]
    used = np.isin(qc, (b"1", b"2", b"3", b"4", b"5", b"8"))
    n = 100 * np.isin(qc, (b"1", b"2", b"5", b"8")).sum() / used.sum()
    grade = "A" if n == 100 else "B" if n >= 75 else "C" if n >= 50 else \
        "D" if n >= 25 else "E" if n > 0 else "F"
    return (grade, "float 1902670, first profile with cycle 10: Reference table 2a letter from "
                   "raw TEMP_QC (good 1,2,5,8; bad 3,4; 0, 9 and blank not used)")


def pres_adjustment():
    ds = load("2900230")
    d = (ds["PRES_ADJUSTED"].values - ds["PRES"].values)[modes(ds) == "D"]
    return (round(float(np.nanmean(d.astype(float))), 3),
            "float 2900230, D-mode profiles: mean of PRES_ADJUSTED minus PRES (dbar) "
            "over levels where both are non-fill")


def salinity_adjustment():
    ds = load("2900233")
    keep = (modes(ds) == "D")[:, None] & (ds["PSAL_ADJUSTED_QC"].values == b"1")
    d = np.abs(ds["PSAL_ADJUSTED"].values - ds["PSAL"].values)[keep]
    return (round(float(np.nanmax(d)), 3),
            "float 2900233, D-mode profiles: largest absolute PSAL_ADJUSTED minus PSAL "
            "where PSAL_ADJUSTED_QC is 1 and PSAL is non-fill")


def profile_gap():
    ds = load("1902671")
    dates = np.sort(ds["JULD"].values[good_date(ds)])
    gaps = np.diff(dates) / np.timedelta64(1, "D")
    return (round(float(gaps.mean()), 3),
            "float 1902671: mean gap in days between consecutive profile dates, "
            "sorted by JULD (good date QC)")


def deepest_pressure():
    ds = load("1902844")
    p = ds["PRES"].values[ds["PRES_QC"].values == b"1"]
    return (round(float(np.nanmax(p)), 3),
            "float 1902844: largest raw PRES with PRES_QC 1, all profiles (dbar)")


def southernmost():
    lows = {}
    for f in ("1902672", "1902673", "1902674"):
        ds = load(f)
        lat = ds["LATITUDE"].values[ds["POSITION_QC"].values == b"1"]
        lows[f] = float(np.nanmin(lat))
    best = min(lows, key=lows.get)
    return ({"float_id": best, "latitude": round(lows[best], 3)},
            "among floats 1902672, 1902673, 1902674: the float with the lowest LATITUDE "
            "where POSITION_QC is 1, and that latitude")


def shallow_temperature():
    ds = load("2900235")
    years = pd.DatetimeIndex(ds["JULD"].values).year.to_numpy()
    pres, temp = ds["PRES"].values, ds["TEMP"].values
    keep = ((good_date(ds) & (years == 2004))[:, None]
            & (ds["PRES_QC"].values == b"1") & (ds["TEMP_QC"].values == b"1")
            & (pres >= 0) & (pres <= 10) & ~np.isnan(temp))
    value = round(float(temp[keep].mean()), 3) if keep.any() else None
    return (value, "float 2900235, profiles dated 2004: mean raw TEMP pooled over levels "
                   "with raw PRES 0 to 10 dbar inclusive, TEMP_QC and PRES_QC both 1 (deg C)")


def box_count():
    total = 0
    for f in ("2900228", "2900229", "2900232"):
        ds = load(f)
        lat, lon = ds["LATITUDE"].values, ds["LONGITUDE"].values
        total += int((np.isin(ds["POSITION_QC"].values, GOOD) & (lat >= 0) & (lat <= 15)
                      & (lon >= 60) & (lon <= 75)).sum())
    return (total, "floats 2900228, 2900229, 2900232: number of profiles with latitude 0 to 15 "
                   "and longitude 60 to 75 inclusive (good position QC)")


COMPUTE = {
    "n2c01": mode_counts, "n2c02": flag4_share, "n2c03": profile_grade,
    "n2c04": pres_adjustment, "n2c05": salinity_adjustment, "n2c06": profile_gap,
    "n2c07": deepest_pressure, "n2c08": southernmost, "n2c09": shallow_temperature,
    "n2c12": box_count,
}


def main():
    rows = [json.loads(line) for line in FILE.read_text(encoding="utf-8").splitlines()]
    for row in rows:
        if row["id"] not in COMPUTE:
            # Flagged by the author. None of these quantities is in the profile files.
            row["reference"] = {"refuse": True, "reason": "the quantity is not in the profile files"}
            row["method"] = "the system should decline the data part"
        else:
            value, method = COMPUTE[row["id"]]()
            if value is None:
                row["answerable"] = False
                value = {"refuse": True, "reason": "no profiles or levels match"}
            row["reference"], row["method"] = value, method
        print(row["id"], row["answerable"], row["reference"])
    FILE.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows),
                    encoding="utf-8")


if __name__ == "__main__":
    main()
