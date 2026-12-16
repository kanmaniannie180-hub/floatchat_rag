"""One text summary per profile, from the raw NetCDF files only.

Same QC rules as eval/reference.py: DATA_MODE R uses raw variables, A and D the
*_ADJUSTED ones; only QC flags 1 and 2; a level needs good pressure; temperature
and salinity are filtered separately; the surface value is the shallowest good
level at 10 dbar or shallower. Levels are sorted by pressure explicitly, so
"surface" and "deepest" never depend on the file's level order.
"""
import hashlib
from pathlib import Path

import numpy as np
import pandas as pd
import xarray as xr

from db.regions import regions_containing, REGIONS

ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT / "views" / "data" / "raw"
GOOD = (b"1", b"2")
SURFACE_LIMIT = 10  # dbar


def data_version():
    """Hash of the raw files' hashes: changes when any NetCDF file changes."""
    h = hashlib.sha256()
    for path in sorted(RAW_DIR.glob("*_prof.nc")):
        h.update(path.name.encode())
        h.update(hashlib.sha256(path.read_bytes()).digest())
    return h.hexdigest()


def _levels(arrays, suffix, i):
    def good(name):
        values = np.array(arrays[name + suffix][i], dtype=float)
        ok = np.isin(arrays[name + suffix + "_QC"][i], GOOD)
        return np.where(ok, values, np.nan)

    pres, temp, psal = good("PRES"), good("TEMP"), good("PSAL")
    keep = ~np.isnan(pres)
    frame = pd.DataFrame({"p": pres[keep], "t": temp[keep], "s": psal[keep]})
    return frame.sort_values("p", kind="stable").reset_index(drop=True)


def _fmt(x, nd=3):
    return f"{x:.{nd}f}".rstrip("0").rstrip(".") if nd else f"{x:.0f}"


def summary_text(float_id, cycle, mode, date, lat, lon, lv):
    pid = f"{float_id}_{cycle}"
    where = "position not available (position QC not good)"
    if not np.isnan(lat):
        names = [REGIONS[k].label for k in regions_containing(lat, lon)]
        area = ", ".join(names) if names else "outside the named regions"
        where = f"at latitude {_fmt(lat)}, longitude {_fmt(lon)} ({area})"
    when = f"recorded {date:%Y-%m-%d}" if not pd.isna(date) else "date not available (date QC not good)"
    parts = [f"Profile {pid}: float {float_id}, cycle {cycle}, {when}, {where}. Data mode {mode}."]
    if lv.empty:
        parts.append("No levels with good pressure.")
        return " ".join(parts)
    parts.append(f"{len(lv)} good pressure levels from {_fmt(lv.p.min(), 1)} to "
                 f"{_fmt(lv.p.max(), 1)} dbar.")

    near = lv[lv.p <= SURFACE_LIMIT]
    surf = []
    for col, label, unit in (("t", "temperature", "°C"), ("s", "salinity", "PSU")):
        ok = near.dropna(subset=[col])
        if len(ok):
            surf.append(f"{label} {_fmt(ok[col].iloc[0])} {unit} at {_fmt(ok.p.iloc[0], 1)} dbar")
    parts.append("Surface (shallowest good level within 10 dbar): " + "; ".join(surf) + "."
                 if surf else "No surface value (no good level within 10 dbar).")

    deep = []
    for col, label, unit in (("t", "temperature", "°C"), ("s", "salinity", "PSU")):
        ok = lv.dropna(subset=[col])
        if len(ok):
            deep.append(f"{label} {_fmt(ok[col].iloc[-1])} {unit} at {_fmt(ok.p.iloc[-1], 1)} dbar")
    parts.append("Deepest good level: " + "; ".join(deep) + "." if deep
                 else "No good temperature or salinity values.")

    rng = []
    for col, label, unit in (("t", "temperature", "°C"), ("s", "salinity", "PSU")):
        ok = lv[col].dropna()
        if len(ok):
            rng.append(f"{label} from {_fmt(ok.min())} to {_fmt(ok.max())} {unit}")
    if rng:
        parts.append("Range: " + "; ".join(rng) + ".")
    return " ".join(parts)


def profile_summaries():
    """Yield (profile_id, text) for every profile in every raw file, in file order."""
    for path in sorted(RAW_DIR.glob("*_prof.nc")):
        float_id = path.name.replace("_prof.nc", "")
        with xr.open_dataset(path) as ds:
            modes = ds["DATA_MODE"].values
            cycles = ds["CYCLE_NUMBER"].values
            juld, juld_qc = ds["JULD"].values, ds["JULD_QC"].values
            lat, lon = ds["LATITUDE"].values, ds["LONGITUDE"].values
            pos_qc = ds["POSITION_QC"].values
            arrays = {}
            for name in ("PRES", "TEMP", "PSAL"):
                for suffix in ("", "_ADJUSTED"):
                    arrays[name + suffix] = ds[name + suffix].values
                    arrays[name + suffix + "_QC"] = ds[name + suffix + "_QC"].values
            for i in range(len(cycles)):
                mode = modes[i].decode()
                lv = _levels(arrays, "" if mode == "R" else "_ADJUSTED", i)
                ok_pos = pos_qc[i] in GOOD
                date = pd.Timestamp(juld[i]) if juld_qc[i] in GOOD else pd.NaT
                text = summary_text(float_id, int(cycles[i]), mode, date,
                                    float(lat[i]) if ok_pos else np.nan,
                                    float(lon[i]) if ok_pos else np.nan, lv)
                yield f"{float_id}_{int(cycles[i])}", text
