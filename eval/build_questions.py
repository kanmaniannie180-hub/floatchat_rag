"""Build the 150-question Phase 3 benchmark.

    python -m eval.build_questions            # writes eval/questions_v2.jsonl and
                                              # eval/profile_retrieval.jsonl; writes
                                              # eval/heldout_ids.txt only if it is absent
    python -m eval.build_questions --check    # verify everything against the files

Categories: 50 concept, 60 numeric, 25 mixed, 15 unanswerable.
* Concept and mixed questions were written by hand from the manuals' section
  structure. NO retriever was run on any of them before they were written.
  `style` is "exact" (uses the manuals' own terms: flag numbers, variable names,
  test names) or "everyday" (describes the idea without those terms).
* Numeric references come from eval/reference.py's raw-NetCDF rules (the same
  helpers); the 25 legacy numeric and the 5 legacy unanswerable questions keep
  their references exactly as in eval/questions.jsonl.
* The 15 legacy retrieval questions are NOT part of the 150: they are copied
  unchanged to eval/profile_retrieval.jsonl. The 5 legacy parser commands are
  left in eval/questions.jsonl only.
"""
import hashlib
import json
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
LEGACY = HERE / "questions.jsonl"
OUT = HERE / "questions_v2.jsonl"
PROFILE_RETRIEVAL = HERE / "profile_retrieval.jsonl"
HELDOUT = HERE / "heldout_ids.txt"
SPLIT_SEED = 20261216
QUOTA = {"concept": 17, "numeric": 20, "mixed": 8, "unanswerable": 5}  # development; rest held out

# ------------------------------------------------------------------ concept (50)
# (style, pair, question, intended manual section(s))
CONCEPT = [
    ("exact", None, "What does QC flag 4 mean in Argo data?", "QC 6.1; UM 3.2"),
    ("exact", None, "What is the difference between QC flag 3 and QC flag 4?", "QC 6.1; UM 3.2"),
    ("exact", None, "What does DATA_MODE = 'R' denote?", "UM 1.7"),
    ("exact", None, "What does DATA_MODE = 'D' mean, and how long after transmission is delayed-mode data meant to be available?", "UM 1.7"),
    ("exact", None, "What does DATA_MODE = 'A' mean for a real-time file, and which variables must be filled?", "QC 2.2.3"),
    ("exact", None, "How is JULD defined in the profile files, and what dates does the Impossible date test accept?", "UM 2.2.2; QC 2.1.2"),
    ("exact", "speed", "What drift speed makes a float fail the Impossible speed test?", "QC 2.1.2"),
    ("exact", "grange", "What pressure range does the Global range test treat as 'probably bad'?", "QC 2.1.2"),
    ("exact", "dinv", "What threshold does the Density inversion test use?", "QC 2.1.2"),
    ("exact", None, "What does the Pressure increasing test check, and when does a measurement fail it?", "QC 2.1.2"),
    ("exact", "spike", "How is the test value of the Spike test computed for temperature and salinity?", "QC 2.1.2"),
    ("exact", None, "What values do PSAL_ADJUSTED and PSAL_ADJUSTED_ERROR take when PSAL_ADJUSTED_QC is 4?", "QC 3.5.2"),
    ("exact", None, "If TEMP is flagged 4, what flag should PSAL receive?", "QC 2.1.4"),
    ("exact", None, "What binary ID is recorded in HISTORY_QCTEST for RTQC test number 19?", "QC 6.3; UM 3.11"),
    ("exact", None, "What do the overall profile quality flags A to F in Reference Table 2a mean?", "QC 6.2; UM 3.2.2"),
    ("exact", None, "What does POSITION_QC = '8' signify in delayed-mode?", "QC 3.2"),
    ("exact", None, "What is Truncated Negative Pressure Drift (TNPD) in APEX floats?", "QC 3.3.2"),
    ("exact", None, "What is the Druck oil microleak defect and how does it show up in pressure data?", "QC 3.3.2"),
    ("exact", None, "What is the Druck pressure sensor 'snowflakes' problem in SBE41 CTDs?", "QC 7"),
    ("exact", None, "What is a GDAC and what does it distribute?", "UM 7.6"),
    ("exact", None, "What does a DAC do in Argo data management?", "UM 7.7"),
    ("exact", None, "What is the WMO Global Telecommunication System (GTS)?", "UM 7.8"),
    ("exact", "frozen", "What does the Frozen profile test detect, and what typical differences between profiles does it assume?", "QC 2.1.2"),
    ("exact", None, "What is the Stuck value test and which QC flag results when it fails?", "QC 2.1.2"),
    ("exact", None, "How is PRESSURE_THRESHOLD defined in the Deepest pressure test?", "QC 2.1.2"),
    ("everyday", None, "How do the scientists tell that a sensor has slowly gone off over time rather than the ocean simply changing?", "QC 3.6.1"),
    ("everyday", "spike", "Why would a float report one reading that jumps far out of line with the readings just above and below it, and how do the checks decide it is wrong?", "QC 2.1.2"),
    ("everyday", None, "How long do you have to wait before the expert-reviewed, corrected data appear?", "UM 1.7; QC 3.5.8"),
    ("everyday", None, "What does a float do during one full trip from going down to coming back up?", "UM 1.6"),
    ("everyday", None, "Which quality marks count as good when the whole profile is given a single grade?", "QC 6.2; UM 3.2.2"),
    ("everyday", None, "What goes wrong with the saltiness readings when a float passes through a sharp change in water temperature?", "QC 3.5.1"),
    ("everyday", "dinv", "What should be flagged when the water deeper down appears lighter than the water above it?", "QC 2.1.2"),
    ("everyday", None, "Can a later check make a bad-data mark less severe than an earlier check set it?", "QC 2.1.4"),
    ("everyday", "speed", "How fast is too fast for a drifting float to plausibly have moved between two fixes?", "QC 2.1.2"),
    ("everyday", "frozen", "What check catches a float that keeps sending back the same profile over and over?", "QC 2.1.2"),
    ("everyday", "grange", "How far above the sea surface can a pressure reading be before it is thrown out?", "QC 2.1.2"),
    ("everyday", None, "Who is responsible for supplying the data and background information about a float to the data centre?", "UM 7.5"),
    ("everyday", None, "How do the data files get from the national centres to the two worldwide archives?", "UM 6.1; 7.7"),
    ("everyday", None, "What naming pattern do the files on the public servers follow?", "UM 4.1"),
    ("everyday", None, "Why does a poison used to keep the sensors clean sometimes make the first few profiles read too fresh?", "QC 6.4"),
    ("everyday", None, "How are the rising speeds of floats worked out for correcting the readings?", "QC 6.8"),
    ("everyday", None, "How are readings taken close to the surface checked differently because the pump is off there?", "QC 2.5"),
    ("everyday", None, "What should a reviewer do when a drift in saltiness is too small for the reference data to resolve?", "QC 3.5.4"),
    ("everyday", None, "Which profiles are good enough to be kept in the collection used to check other floats?", "QC 6.5; 6.6"),
    ("everyday", None, "What do reviewers do with a bad point they spot by eye on a plot of a profile?", "QC 3.5.2; 3.1"),
    ("everyday", None, "How should the software and reference data used for a correction be written down in the file?", "UM 5.1"),
    ("everyday", None, "What does it mean to calibrate a measured quantity?", "UM 7.4"),
    ("everyday", None, "For how long does one of these instruments typically keep drifting and measuring in the ocean?", "UM 1.6"),
    ("everyday", None, "How is it recorded when a check or a person changes a stored value?", "UM 5.4"),
    ("everyday", None, "Where can I find the programs the community uses to check data quality?", "QC 6.10"),
]
assert len(CONCEPT) == 50

# ------------------------------------------------------------------ mixed (25)
# (style, pair, question, data key, intended manual section(s))
MIXED = [
    ("exact", "d", "What does DATA_MODE = 'D' mean, and how many profiles in the dataset are in that mode?", "count_D", "UM 1.7"),
    ("everyday", "d", "Which profiles have been through expert review and correction, and how many profiles in this dataset are like that?", "count_D", "UM 1.7"),
    ("exact", "r", "What does DATA_MODE = 'R' denote, and how many profiles are in real-time mode?", "count_R", "UM 1.7"),
    ("everyday", "r", "How soon after a float surfaces are its raw readings meant to be released, and how many profiles in this dataset are still in that raw state?", "count_R", "UM 1.7"),
    ("exact", None, "What does DATA_MODE = 'A' mean, and how many profiles are in that mode?", "count_A", "QC 2.2.3"),
    ("exact", None, "How many profiles of float 1902845 have DATA_MODE 'A', and what does that mode mean?", "count_A_1902845", "QC 2.2.3"),
    ("exact", None, "What does QC flag 2 mean, and what was the surface salinity for float 1902669, cycle 5?", "legacy:q02", "QC 6.1"),
    ("everyday", None, "Which quality marks tell you a reading can be trusted, and what was the surface temperature of float 1900121, cycle 1?", "legacy:q01", "QC 6.1; 6.2"),
    ("exact", "juld", "What is JULD and how does it count days, and on what date did float 1900121 record its first profile?", "legacy:q16", "UM 2.2.2"),
    ("everyday", "juld", "How do the data files keep track of when a profile was taken, and when was float 1900121's first profile?", "legacy:q16", "UM 2.2.2"),
    ("exact", None, "What range of dates does the Impossible date test accept, and on what date did float 2900228 record its last profile?", "last_date_2900228", "QC 2.1.2"),
    ("exact", None, "What temperature range does the Global range test accept, and what is the highest temperature recorded in the dataset?", "legacy:q19", "QC 2.1.2"),
    ("everyday", None, "What is the saltiest water the quality checks accept as realistic, and what is the highest salinity recorded anywhere in the dataset?", "legacy:q18", "QC 2.1.2"),
    ("everyday", None, "What is the coldest water the checks consider believable, and what is the lowest temperature recorded in the dataset?", "legacy:q20", "QC 2.1.2"),
    ("exact", None, "What depth does the Deep-Argo program aim to sample to, and what is the deepest pressure reached by any float in the dataset?", "legacy:q21", "QC 2.6"),
    ("exact", None, "What latitude and longitude ranges does the Impossible location test accept, and how far south did any profile in the dataset go?", "min_lat", "QC 2.1.2"),
    ("everyday", None, "What makes a reported position sensible in the quality checks, and what is the northernmost latitude of any profile in the dataset?", "max_lat", "QC 2.1.2"),
    ("exact", None, "What is a float cycle, and what is the latest cycle number of float 2900226?", "legacy:q15", "UM 1.6"),
    ("everyday", None, "What does one complete trip of a float consist of, and how many profiles did float 1900121 record?", "legacy:q14", "UM 1.6"),
    ("exact", None, "What is PSAL, and what is the average salinity between 200 and 1000 dbar for float 2900226, cycle 1?", "legacy:q08", "UM 2.2.2"),
    ("everyday", None, "Which parameters does a core Argo profile file contain, and how deep did float 1902673 go on cycle 15?", "maxpres_1902673_15", "UM 4.1"),
    ("everyday", None, "What is it called when a salinity sensor slowly reads too high or too low, and what is the minimum salinity in float 1900121, cycle 10?", "legacy:q06", "QC 3.5.3; 3.6.1"),
    ("everyday", None, "When might an expert decide to adjust a float's salinity readings, and what was the average salinity of float 1902670 over the top 100 dbar in cycle 5?", "bandmean_S_1902670_5", "QC 3.5.4"),
    ("exact", None, "What does the Argo ocean code table say about where the Indian Ocean begins, and how many profiles in the dataset lie in the Arabian Sea box (5-25°N, 60-75°E)?", "count_arabian", "UM 3.13"),
    ("everyday", None, "Who is responsible for providing a float's data to the data centre, and how many floats are in the dataset?", "legacy:q12", "UM 7.5"),
]
assert len(MIXED) == 25

# ------------------------------------------------------------------ unanswerable (15)
UNANSWERABLE_NEW = [  # (question, reason)
    ("What was the average surface temperature across all floats in 2015?", "no profiles dated 2010 to 2022"),
    ("What was the mean surface salinity of the Bay of Bengal in 2012?", "no profiles dated 2010 to 2022"),
    ("What was the maximum temperature recorded in the Arabian Sea during 2010?", "no profiles dated 2010 to 2022"),
    ("Show me the temperature profile of float 2900228 from March 2018.", "no profiles dated 2010 to 2022"),
    ("How did surface temperature in 2019 compare with 2005?", "no profiles dated 2010 to 2022"),
    ("What was the deepest pressure reached by any float in 2021?", "no profiles dated 2010 to 2022"),
    ("What was the average temperature between 0 and 100 dbar near Sri Lanka in the summer of 2013?", "no profiles dated 2010 to 2022"),
    ("What was the lowest salinity recorded during 2022 in the Arabian Sea?", "no profiles dated 2010 to 2022"),
    ("What was the surface temperature of float 1900121, cycle 150?", "float 1900121 has cycles 1 to 99 only"),
    ("What will the average surface temperature in the Bay of Bengal be in 2030?", "forecasts are not in the data"),
]


def sha256(text):
    return hashlib.sha256(text.encode("utf8")).hexdigest()


def build_numeric_new(R, legacy_ref):
    """35 new numeric questions: (question, reference, method, paraphrase_of or None)."""
    P, T = R.profiles, R.table
    SH = R.SHALLOW
    out = []

    def add(q, ref, method, para=None):
        assert not (isinstance(ref, float) and ref != ref), q  # NaN: no data for this profile
        out.append((q, round(ref, 3) if isinstance(ref, float) else ref, method, para))

    # paraphrases of legacy questions: same reference
    add("Give me the sea surface temperature for the first cycle of float 1900121.",
        legacy_ref["q01"], SH + " (°C)", "q01")
    add("How many profiles did float 1900121 report in total?", legacy_ref["q14"],
        "profiles in the raw file", "q14")
    add("What's the deepest pressure float 2900226 reached on cycle 10?", legacy_ref["q03"],
        "max good pressure (dbar)", "q03")
    add("How many profiles were taken during 2005?", legacy_ref["q23"],
        "profiles with good date in 2005 (UTC)", "q23")
    add("Which float has recorded the greatest number of profiles, and what is that number?",
        legacy_ref["q17"], "profile count per float, ties included", "q17")
    # single profiles
    add("Give me the sea surface temperature from float 1902670, cycle 20.",
        R.surface("1902670", 20, "temperature"), SH + " (°C)")
    add("How salty was the water at the surface for float 2900228, cycle 100?",
        R.surface("2900228", 100, "salinity"), SH + " (PSU)")
    add("What is the temperature at the deepest point sampled by float 1900122, cycle 10?",
        R.deepest("1900122", 10, "temperature"), R.DEEP + " (°C)")
    add("What was the deepest salinity reading of float 1902671, cycle 30?",
        R.deepest("1902671", 30, "salinity"), R.DEEP + " (PSU)")
    add("Highest temperature measured by float 2900226 on cycle 50?",
        float(R.one("2900226", 50).temperature.max()), "max over good levels (°C)")
    add("What is the lowest salinity in cycle 40 of float 2900228?",
        float(R.one("2900228", 40).salinity.min()), "min over good levels (PSU)")
    add("How deep did float 1902673 go on cycle 15?",
        float(R.one("1902673", 15).pressure.max()), "max good pressure (dbar)")
    add("What is the average temperature from 100 to 300 dbar for float 1902672, cycle 12?",
        R.band_mean("1902672", 12, "temperature", 100, 300),
        "unweighted mean of good levels, 100-300 dbar (°C)")
    add("Mean salinity of the top 100 dbar for float 2900229, cycle 20.",
        R.band_mean("2900229", 20, "salinity", 0, 100),
        "unweighted mean of good levels, 0-100 dbar (PSU)")
    add("What is the temperature difference between the surface and the deepest level of float 1902677, cycle 3?",
        R.surface("1902677", 3, "temperature") - R.deepest("1902677", 3, "temperature"),
        "surface minus deepest good temperature (°C)")
    add("At what pressure does the temperature first fall below 15 °C for float 2900230, cycle 7?",
        float(R.one("2900230", 7).query("temperature < 15").pressure.iloc[0]),
        "first good level below 15 °C (dbar)")
    add("How much did surface salinity change between cycle 2 and cycle 20 of float 1902670?",
        R.surface("1902670", 20, "salinity") - R.surface("1902670", 2, "salinity"),
        "cycle 20 minus cycle 2, surface values (PSU)")
    add("What is the mean temperature between 500 and 1000 dbar for float 1902673, cycle 20?",
        R.band_mean("1902673", 20, "temperature", 500, 1000),
        "unweighted mean of good levels, 500-1000 dbar (°C)")
    # floats and dates
    add("How many profiles did float 2900228 record?", int(len(R.of_float("2900228"))),
        "profiles in the raw file")
    add("What is the last cycle number reported by float 1902785?", R.latest_cycle("1902785"),
        "max cycle number")
    add("When did float 1902669 report its most recent profile?",
        str(R.of_float("1902669").date.max().date()), "latest date with good date QC (UTC)")
    add("On what date was the first profile of float 2900256?",
        str(R.of_float("2900256").date.min().date()), "earliest date with good date QC (UTC)")
    add("How many profiles were recorded in 2024?", int((P.date.dt.year == 2024).sum()),
        "profiles with good date in 2024 (UTC)")
    add("How many profiles were recorded in the Bay of Bengal (5-25°N, 80-100°E) in 2025?",
        int((R.in_region(T, "bengal") & (T.date.dt.year == 2025)).sum()),
        "good position inside the box and good date in 2025")
    add("How many Arabian Sea (5-25°N, 60-75°E) profiles were recorded in 2024?",
        int((R.in_region(T, "arabian") & (T.date.dt.year == 2024)).sum()),
        "good position inside the box and good date in 2024")
    add("How many profiles in total are there near Sri Lanka (5-15°N, 75-85°E)?",
        int(R.in_region(T, "srilanka").sum()), "good position inside the box")
    add("How many profiles are there near the Maldives (1°S-8°N, 72-74°E)?",
        int(R.in_region(T, "maldives").sum()), "good position inside the box")
    # dataset level
    add("What is the average surface salinity of profiles in the Arabian Sea (5-25°N, 60-75°E)?",
        float(T[R.in_region(T, "arabian")].surface_sal.mean()),
        "mean over profiles that have a surface salinity (PSU)")
    add("What is the mean surface temperature near Sri Lanka (5-15°N, 75-85°E)?",
        float(T[R.in_region(T, "srilanka")].surface_temp.mean()),
        "mean over profiles that have a surface temperature (°C)")
    add("How many profiles have a surface salinity above 36 PSU?",
        int((T.surface_sal > 36).sum()), "profiles whose surface salinity exceeds 36 PSU")
    add("How many profiles have a surface temperature below 25 °C?",
        int((T.surface_temp < 25).sum()), "profiles whose surface temperature is below 25 °C")
    add("How many profiles reached deeper than 1500 dbar?",
        int((T.max_pres > 1500).sum()), "profiles whose maximum good pressure exceeds 1500 dbar")
    add("What is the lowest salinity recorded anywhere in the dataset, and in which profile?",
        R.extreme("salinity", "idxmin"), "min over all good levels (PSU)")
    counts = P.float_id.value_counts()
    add("Which float has the fewest profiles, and how many?",
        {"float_ids": sorted(counts.loc[counts == counts.min()].index), "count": int(counts.min())},
        "profile count per float, ties included")
    years = P.date.dt.year.value_counts()
    add("In which year were the most profiles recorded, and how many?",
        {"year": int(years.idxmax()), "count": int(years.max())}, "profiles per good-date year (UTC)")
    assert len(out) == 35, len(out)
    return out


def mixed_data(R, key, legacy_ref):
    P = R.profiles
    if key.startswith("legacy:"):
        return legacy_ref[key.split(":")[1]]
    if key.startswith("count_") and key.count("_") == 1:
        tag = key.split("_")[1]
        if tag in "RAD":
            return int((P.data_mode == tag).sum())
        assert tag == "arabian"
        return int(R.in_region(R.table, "arabian").sum())
    if key == "count_A_1902845":
        return int(((P.data_mode == "A") & (P.float_id == "1902845")).sum())
    if key == "last_date_2900228":
        return str(R.of_float("2900228").date.max().date())
    if key == "min_lat":
        return round(float(P.lat.min()), 3)
    if key == "max_lat":
        return round(float(P.lat.max()), 3)
    if key == "maxpres_1902673_15":
        return round(float(R.one("1902673", 15).pressure.max()), 3)
    if key == "bandmean_S_1902670_5":
        return round(R.band_mean("1902670", 5, "salinity", 0, 100), 3)
    raise KeyError(key)


def assign_split(records):
    """Groups (paraphrase pairs) stay on one side. Seeded, per category; the first
    seed whose development side has exactly QUOTA[category] questions and, for
    concept and mixed, a style balance within 1 is used."""
    split = {}
    for cat, quota in QUOTA.items():
        rows = [r for r in records if r["category"] == cat]
        groups = {}
        for r in rows:
            groups.setdefault(r["group"], []).append(r)
        names = sorted(groups)
        for attempt in range(10000):
            rng = random.Random(f"{SPLIT_SEED}-{cat}-{attempt}")
            order = names[:]
            rng.shuffle(order)
            dev, size = [], 0
            for g in order:
                if size + len(groups[g]) <= quota:
                    dev.append(g)
                    size += len(groups[g])
            if size != quota:
                continue
            if cat in ("concept", "mixed"):
                dev_rows = [r for g in dev for r in groups[g]]
                ex = sum(r["style"] == "exact" for r in dev_rows)
                total_ex = sum(r["style"] == "exact" for r in rows)
                if abs(ex - (len(dev_rows) - ex)) > 1 or \
                        abs((total_ex - ex) - ((len(rows) - total_ex) - (len(dev_rows) - ex))) > 3:
                    continue
            for g in names:
                for r in groups[g]:
                    split[r["id"]] = "dev" if g in dev else "heldout"
            break
        else:
            raise SystemExit(f"no split found for {cat}")
    return split


def build():
    from eval import reference as R
    legacy = [json.loads(line) for line in open(LEGACY, encoding="utf8")]
    by_id = {q["id"]: q for q in legacy}
    legacy_ref = {k: v["reference"] for k, v in by_id.items()}
    records = []

    def add(category, **kw):
        n = sum(r["category"] == category for r in records) + 1
        rid = {"concept": "c", "numeric": "n", "mixed": "m", "unanswerable": "u"}[category] + f"{n:02d}"
        rec = {"id": rid, "category": category, "style": kw.pop("style", None),
               "group": kw.pop("group", None) or f"g-{rid}", **kw}
        records.append(rec)
        return rec

    pair_group = {}
    for style, pair, q, topic in CONCEPT:
        g = pair_group.setdefault(("c", pair), f"p-c-{pair}") if pair else None
        add("concept", style=style, group=g, question=q, reference=None,
            method="relevant chunk IDs, see eval/labels.jsonl (draft until approved)",
            topic=topic, source="new")
    legacy_numeric = [q for q in legacy if q["category"] == "numeric"]
    assert len(legacy_numeric) == 25
    id_of = {}
    for q in legacy_numeric:
        rec = add("numeric", question=q["question"], reference=q["reference"], method=q["method"],
                  source="legacy", legacy_id=q["id"])
        id_of[q["id"]] = rec
    for question, ref, method, para in build_numeric_new(R, legacy_ref):
        rec = add("numeric", question=question, reference=ref, method=method, source="new")
        if para:
            group = f"p-n-{para}"
            id_of[para]["group"] = group
            rec["group"] = group
    for style, pair, q, key, topic in MIXED:
        g = f"p-m-{pair}" if pair else None
        add("mixed", style=style, group=g, question=q,
            reference={"data": mixed_data(R, key, legacy_ref)},
            method="data part from the raw-NetCDF rules; concept part labelled in eval/labels.jsonl",
            topic=topic, source="new")
    for q in legacy:
        if q["category"] == "unanswerable":
            add("unanswerable", question=q["question"], reference=q["reference"], method=q["method"],
                source="legacy", legacy_id=q["id"])
    for question, reason in UNANSWERABLE_NEW:
        add("unanswerable", question=question, reference={"refuse": True, "reason": reason},
            method="the system should say it cannot answer", source="new")
    counts = {c: sum(r["category"] == c for r in records) for c in QUOTA}
    assert counts == {"concept": 50, "numeric": 60, "mixed": 25, "unanswerable": 15}, counts
    assert len({r["question"] for r in records}) == 150, "duplicate question text"
    return records, [q for q in legacy if q["category"] == "retrieval"]


def heldout_text(records, split):
    rows = [f"{r['id']}\t{sha256(r['question'])}" for r in records if split[r["id"]] == "heldout"]
    body = "\n".join(rows)
    return ("# Frozen held-out question list (100 questions). Each line: id, SHA-256 of the question text.\n"
            "# Committed before any labels or metrics existed. Do not edit; do not tune on these.\n"
            + body + f"\n# list sha256 {sha256(body)}\n")


def dumps(records):
    return "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in records)


if __name__ == "__main__":
    records, retrieval = build()
    split = assign_split(records)
    legacy_lines = [l for l in open(LEGACY, encoding="utf8") if json.loads(l)["category"] == "retrieval"]
    if "--check" in sys.argv:
        assert OUT.read_text(encoding="utf8") == dumps(records), "questions_v2.jsonl differs"
        assert HELDOUT.read_text(encoding="utf8") == heldout_text(records, split), "held-out list differs"
        assert PROFILE_RETRIEVAL.read_text(encoding="utf8") == "".join(legacy_lines)
        print("ok")
    else:
        OUT.write_text(dumps(records), encoding="utf8", newline="\n")
        PROFILE_RETRIEVAL.write_text("".join(legacy_lines), encoding="utf8", newline="\n")
        existed = HELDOUT.exists()
        if not existed:
            HELDOUT.write_text(heldout_text(records, split), encoding="utf8", newline="\n")
        print("wrote", len(records), "questions; held-out file",
              "kept (frozen)" if existed else "written")
    import collections
    for cat in QUOTA:
        for side in ("dev", "heldout"):
            rs = [r for r in records if r["category"] == cat and split[r["id"]] == side]
            print(f"{cat:13s}{side:8s}{len(rs):4d}", dict(collections.Counter(r["style"] for r in rs)) if cat in ("concept", "mixed") else "")
