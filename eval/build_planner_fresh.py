"""References for the 20 fresh planner questions, from the raw NetCDF files only.

    python -m eval.build_planner_fresh     # writes eval/planner_fresh.jsonl

The questions (planner_fresh_questions.json) were written by a separate Claude
subagent from a description of the data, after the planner fixes were committed.
`expressible` says whether the planner's plan types can state the question at
all. It was set before the planner was run on any of them.
"""
import json
from pathlib import Path

import pandas as pd

from eval import reference as ref

HERE = Path(__file__).resolve().parent
P, L, T = ref.profiles, ref.levels, ref.table


def in_box(frame, key):
    lat0, lat1, lon0, lon1 = ref.REGIONS[key]
    return frame[frame.lat.between(lat0, lat1) & frame.lon.between(lon0, lon1)]


def f09():
    keys = ref.of_float("1902671").query("data_mode == 'D'")[["float_id", "cycle"]]
    rows = L.merge(keys, on=["float_id", "cycle"])
    return float(rows[rows.pressure.between(200, 300)].temperature.mean())


def f10():
    box = in_box(P, "bengal")
    return int(((box.date >= pd.Timestamp("2023-01-01")) & (box.data_mode != "R")).sum())


def f11():
    box = in_box(T, "arabian")
    return float(box[(box.date.dt.year == 2004) & box.date.dt.month.between(6, 9)].surface_temp.max())


def f13():
    rows = L[(L.float_id == "2900229") & (L.cycle <= 40) & (L.pressure > 1000)]
    return float(rows.salinity.mean())


def f16():
    jan = T[T.date.dt.month == 1]
    return float(jan.groupby("float_id").surface_temp.mean().dropna().mean())


def f17():
    n = P.groupby("float_id").size()
    return {"float_ids": sorted(n[n == n.min()].index), "count": int(n.min())}


def position(float_id, cycle):
    row = P[(P.float_id == float_id) & (P.cycle == cycle)].iloc[0]
    return {"lat": float(row.lat), "lon": float(row.lon)}


# id -> (expressible, reference or None when the data cannot answer it)
def references():
    return {
        "f01": (True, int(len(ref.of_float("2900228")))),
        "f02": (True, ref.surface("1902670", 12, "temperature")),
        "f03": (True, ref.of_float("2900226").date.min().strftime("%Y-%m-%d")),
        "f04": (True, float(L[L.float_id == "1902675"].salinity.max())),
        "f05": (False, position("2900230", 50)),                      # no position output
        "f06": (True, float(ref.one("1902767", 20).pressure.max())),
        "f07": (True, int(len(in_box(P, "bengal")))),
        "f08": (True, float(in_box(T, "arabian").surface_sal.mean())),
        "f09": (False, f09()),                                        # data mode filter
        "f10": (False, f10()),                                        # data mode, "from 2023 on"
        # no Arabian Sea profile is dated June to September 2004, so there is no answer
        "f11": (False, None if pd.isna(f11()) else f11()),
        "f12": (False, int((in_box(P, "srilanka").float_id != "2900228").sum())),  # exclusion
        "f13": (False, f13()),                                        # cycle limit
        "f14": (False, int(((P.date.dt.year == 2008) & (P.data_mode == "D")).sum())),  # data mode
        "f15": (False, int(((T.lat > 15) & (T.max_pres >= 1500)).sum())),  # latitude limit
        "f16": (False, f16()),                                        # mean of per-float means
        "f17": (True, f17()),
        "f18": (True, {"arabian_sea": float(in_box(T, "arabian").surface_sal.mean()),
                       "bay_of_bengal": float(in_box(T, "bengal").surface_sal.mean())}),
        "f19": (True, None),
        "f20": (True, None),
    }


def main():
    questions = json.loads((HERE / "planner_fresh_questions.json").read_text(encoding="utf8"))
    refs = references()
    assert [q["id"] for q in questions] == list(refs)
    rows = [dict(q, expressible=refs[q["id"]][0], reference=refs[q["id"]][1]) for q in questions]
    (HERE / "planner_fresh.jsonl").write_text(
        "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf8", newline="\n")
    for r in rows:
        print(r["id"], r["expressible"], r["reference"])


if __name__ == "__main__":
    main()
