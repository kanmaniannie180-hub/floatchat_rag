"""
Build eval/questions.jsonl: 50 questions with reference answers computed
from the raw NetCDF files only (never from views/data/processed).

QC rules (see eval/README.md):
  * DATA_MODE 'R'       -> raw variables
  * DATA_MODE 'A' / 'D' -> *_ADJUSTED variables
  * only QC flags 1 and 2 are kept, for values, position and date

Usage:  python eval/reference.py
"""
import json
from pathlib import Path

import numpy as np
import pandas as pd
import xarray as xr

ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT / "views" / "data" / "raw"
OUT = Path(__file__).resolve().parent / "questions.jsonl"

GOOD = (b"1", b"2")
SURFACE_LIMIT = 10  # dbar; a deeper level is not a surface value

REGIONS = {  # lat_min, lat_max, lon_min, lon_max
    "arabian": (5, 25, 60, 75),
    "bengal": (5, 25, 80, 100),
    "srilanka": (5, 15, 75, 85),
    "maldives": (-1, 8, 72, 74),
}


# ---------------------------------------------------------------- loading
def load_raw():
    levels, profiles = [], []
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
                suffix = "" if mode == "R" else "_ADJUSTED"

                def good(name):
                    values = np.array(arrays[name + suffix][i], dtype=float)
                    ok = np.isin(arrays[name + suffix + "_QC"][i], GOOD)
                    return np.where(ok, values, np.nan)

                pres, temp, psal = good("PRES"), good("TEMP"), good("PSAL")
                position_ok = pos_qc[i] in GOOD
                date = pd.Timestamp(juld[i]) if juld_qc[i] in GOOD else pd.NaT
                key = {"float_id": float_id, "cycle": int(cycles[i])}

                profiles.append({
                    **key,
                    "data_mode": mode,
                    "date": date,
                    "lat": float(lat[i]) if position_ok else np.nan,
                    "lon": float(lon[i]) if position_ok else np.nan,
                })
                keep = ~np.isnan(pres)
                levels.append(pd.DataFrame({
                    **key,
                    "pressure": pres[keep],
                    "temperature": temp[keep],
                    "salinity": psal[keep],
                }))

    levels = pd.concat(levels, ignore_index=True)
    levels = levels.sort_values(["float_id", "cycle", "pressure"], kind="stable")
    return pd.DataFrame(profiles), levels


profiles, levels = load_raw()


def surface_values(column):
    """Shallowest good value per profile, only from levels within SURFACE_LIMIT."""
    near = levels[levels.pressure <= SURFACE_LIMIT].dropna(subset=[column])
    return near.groupby(["float_id", "cycle"])[column].first()


def per_profile():
    """One row per profile with the summaries used by the retrieval criteria."""
    grouped = levels.groupby(["float_id", "cycle"])
    summary = grouped.agg(
        max_pres=("pressure", "max"),
        temp_max=("temperature", "max"),
        sal_min=("salinity", "min"),
        sal_max=("salinity", "max"),
    )
    with_temp = levels.dropna(subset=["temperature"]).groupby(["float_id", "cycle"])
    summary["surface_temp"] = surface_values("temperature")
    summary["surface_sal"] = surface_values("salinity")
    summary["deep_temp"] = with_temp["temperature"].last()
    return profiles.merge(summary.reset_index(), on=["float_id", "cycle"], how="left")


table = per_profile()


# ---------------------------------------------------------------- helpers
def one(float_id, cycle):
    rows = levels[(levels.float_id == float_id) & (levels.cycle == cycle)]
    assert len(rows), f"no good levels for {float_id}_{cycle}"
    return rows


def surface(float_id, cycle, column):
    rows = one(float_id, cycle)
    values = rows[rows.pressure <= SURFACE_LIMIT][column].dropna()
    assert len(values), f"no surface {column} for {float_id}_{cycle}"
    return float(values.iloc[0])


def deepest(float_id, cycle, column):
    return float(one(float_id, cycle)[column].dropna().iloc[-1])


def band_mean(float_id, cycle, column, low, high):
    rows = one(float_id, cycle)
    return float(rows[rows.pressure.between(low, high)][column].mean())


def of_float(float_id):
    return profiles[profiles.float_id == float_id]


def latest_cycle(float_id):
    return int(of_float(float_id).cycle.max())


def extreme(column, pick):
    row = levels.loc[getattr(levels[column], pick)()]
    return {"value": float(row[column]), "profile": f"{row.float_id}_{row.cycle}"}


def in_region(frame, name):
    lat_min, lat_max, lon_min, lon_max = REGIONS[name]
    return frame.lat.between(lat_min, lat_max) & frame.lon.between(lon_min, lon_max)


def ids(mask):
    return sorted(f"{r.float_id}_{r.cycle}" for r in table[mask].itertuples())


# ---------------------------------------------------------------- questions
questions = []


def add(category, question, reference, method):
    if isinstance(reference, float):
        assert not np.isnan(reference), question
        reference = round(reference, 3)
    questions.append({
        "id": f"q{len(questions) + 1:02d}",
        "category": category,
        "question": question,
        "reference": reference,
        "method": method,
    })


SHALLOW = f"value at the shallowest good level, at most {SURFACE_LIMIT} dbar"
DEEP = "value at the deepest good pressure"

# 25 numeric
add("numeric", "What was the surface temperature for float 1900121, cycle 1?",
    surface("1900121", 1, "temperature"), SHALLOW + " (°C)")
add("numeric", "What was the surface salinity for float 1902669, cycle 5?",
    surface("1902669", 5, "salinity"), SHALLOW + " (PSU)")
add("numeric", "What is the maximum pressure reached by float 2900226 on cycle 10?",
    float(one("2900226", 10).pressure.max()), "max good pressure (dbar)")
add("numeric", "What was the temperature at the deepest level of float 1902669, cycle 3?",
    deepest("1902669", 3, "temperature"), DEEP + " (°C)")
add("numeric", "What is the maximum temperature recorded by float 1902670 on cycle 2?",
    float(one("1902670", 2).temperature.max()), "max over good levels (°C)")
add("numeric", "What is the minimum salinity in float 1900121, cycle 10?",
    float(one("1900121", 10).salinity.min()), "min over good levels (PSU)")
add("numeric", "What is the mean temperature between 0 and 50 dbar for float 1900121, cycle 5?",
    band_mean("1900121", 5, "temperature", 0, 50), "unweighted mean of good levels, 0-50 dbar (°C)")
add("numeric", "What is the average salinity between 200 and 1000 dbar for float 2900226, cycle 1?",
    band_mean("2900226", 1, "salinity", 200, 1000), "unweighted mean of good levels, 200-1000 dbar (PSU)")
add("numeric", "How much warmer was the surface than the deepest level for float 2900256, cycle 5?",
    surface("2900256", 5, "temperature") - deepest("2900256", 5, "temperature"),
    "surface minus deepest good temperature (°C)")
add("numeric", "How did surface temperature change from cycle 1 to cycle 5 of float 1900121?",
    surface("1900121", 5, "temperature") - surface("1900121", 1, "temperature"),
    "cycle 5 minus cycle 1, surface values (°C)")
add("numeric", "At what pressure does temperature first drop below 20 °C for float 1900121, cycle 1?",
    float(one("1900121", 1).query("temperature < 20").pressure.iloc[0]), "first good level below 20 °C (dbar)")
add("numeric", "How many floats are in the dataset?",
    int(profiles.float_id.nunique()), "distinct float files")
add("numeric", "How many profiles are in the dataset?",
    int(len(profiles)), "all profiles in the raw files")
add("numeric", "How many profiles did float 1900121 record?",
    int(len(of_float("1900121"))), "profiles in the raw file")
add("numeric", "What is the latest cycle number of float 2900226?",
    latest_cycle("2900226"), "max cycle number")
add("numeric", "On what date did float 1900121 record its first profile?",
    str(of_float("1900121").date.min().date()), "earliest date with good date QC (UTC)")
add("numeric", "Which float has the most profiles, and how many?",
    {"float_ids": sorted(profiles.float_id.value_counts().loc[lambda s: s == s.max()].index),
     "count": int(profiles.float_id.value_counts().max())}, "profile count per float, ties included")
add("numeric", "What is the highest salinity recorded anywhere in the dataset, and in which profile?",
    extreme("salinity", "idxmax"), "max over all good levels (PSU)")
add("numeric", "What is the highest temperature recorded anywhere in the dataset, and in which profile?",
    extreme("temperature", "idxmax"), "max over all good levels (°C)")
add("numeric", "What is the lowest temperature recorded anywhere in the dataset, and in which profile?",
    extreme("temperature", "idxmin"), "min over all good levels (°C)")
add("numeric", "What is the deepest pressure reached by any float, and in which profile?",
    extreme("pressure", "idxmax"), "max over all good levels (dbar)")
add("numeric", "How many profiles have a surface temperature above 29 °C?",
    int((table.surface_temp > 29).sum()), "profiles whose surface temperature exceeds 29 °C")
add("numeric", "How many profiles were recorded in 2005?",
    int((profiles.date.dt.year == 2005).sum()), "profiles with good date in 2005 (UTC)")
add("numeric", "How many profiles in the Arabian Sea (5-25°N, 60-75°E) were recorded in 2004?",
    int((in_region(table, "arabian") & (table.date.dt.year == 2004)).sum()),
    "good position inside the box and good date in 2004")
add("numeric", "What is the average surface temperature of profiles in the Bay of Bengal (5-25°N, 80-100°E)?",
    float(table[in_region(table, "bengal")].surface_temp.mean()),
    "mean over profiles that have a surface temperature (°C)")

# 15 retrieval: reference is the full set of relevant profile IDs
RETRIEVAL = "relevant profile IDs; "
for question, mask, rule in [
    ("Find profiles with low salinity in the Bay of Bengal.",
     in_region(table, "bengal") & (table.sal_min < 33), "box bengal, min salinity < 33"),
    ("Find profiles with high salinity in the Arabian Sea.",
     in_region(table, "arabian") & (table.sal_max > 35.5), "box arabian, max salinity > 35.5"),
    ("Show me profiles recorded near Sri Lanka.",
     in_region(table, "srilanka"), "box srilanka (5-15°N, 75-85°E)"),
    ("Which profiles indicate deep ocean conditions?",
     table.max_pres > 1500, "max pressure > 1500 dbar"),
    ("Which profiles only sampled the upper ocean, shallower than 500 dbar?",
     table.max_pres < 500, "max pressure < 500 dbar"),
    ("Find profiles with very warm surface water above 30 °C.",
     table.surface_temp > 30, "surface temperature > 30 °C"),
    ("Find cold water profiles that never exceed 20 °C.",
     table.temp_max < 20, "max temperature < 20 °C"),
    ("Show Arabian Sea profiles from 2004.",
     in_region(table, "arabian") & (table.date.dt.year == 2004), "box arabian, year 2004"),
    ("Show profiles from float 2900226.",
     table.float_id == "2900226", "float 2900226"),
    ("Find low salinity profiles near Sri Lanka.",
     in_region(table, "srilanka") & (table.sal_min < 33), "box srilanka, min salinity < 33"),
    ("Which profiles show weak stratification between surface and deep water?",
     (table.surface_temp - table.deep_temp) < 8, "surface minus deepest temperature < 8 °C"),
    ("Find profiles from south of 30°S.",
     table.lat < -30, "latitude < -30"),
    ("Show Bay of Bengal profiles recorded since 2020.",
     in_region(table, "bengal") & (table.date.dt.year >= 2020), "box bengal, year >= 2020"),
    ("Find profiles near the Maldives.",
     in_region(table, "maldives"), "box maldives (1°S-8°N, 72-74°E)"),
    ("Find profiles with surface salinity events above 36.5 PSU.",
     table.surface_sal > 36.5, "surface salinity > 36.5"),
]:
    relevant = ids(mask)
    assert relevant, question
    add("retrieval", question, relevant, RETRIEVAL + rule)

# 5 parser commands (the app's rule-based Query Assistant)
for question, expected in [
    ("show all trajectories", {"intent": "all_trajectories"}),
    ("show float 1900122", {"intent": "float_trajectory", "float_id": "1900122"}),
    ("Show latest temperature profile",
     {"intent": "latest_profile", "parameter": "temperature"}),
    ("compare cycle 1 and 5", {"intent": "compare_cycles", "compare_cycles": [1, 5]}),
    ("show temperature of float 1900121",
     {"float_id": "1900121", "parameter": "temperature", "cycle": None}),
]:
    add("parser", question, expected, "expected parser fields")

# 5 unanswerable
for question, reason in [
    ("What was the dissolved oxygen concentration for float 1900121, cycle 1?",
     "oxygen is not in the data"),
    ("Which profile has the highest chlorophyll level?", "chlorophyll is not in the data"),
    ("What is the average surface temperature in the North Pacific?",
     "no profiles in the Pacific"),
    ("What was the surface salinity in the Arabian Sea in 1995?", "data starts in 2002"),
    ("What is the maximum depth reached by float 9999999?", "no such float"),
]:
    add("unanswerable", question, {"refuse": True, "reason": reason},
        "the system should say it cannot answer")

assert len(questions) == 50

if __name__ == "__main__":
    OUT.write_text(
        "".join(json.dumps(q, ensure_ascii=False) + "\n" for q in questions),
        encoding="utf-8",
    )
    for q in questions:
        ref = q["reference"]
        if q["category"] == "retrieval":
            ref = f"{len(ref)} relevant"
        print(q["id"], q["category"], ref)
    print("raw profiles:", len(profiles), "| good levels:", len(levels))
