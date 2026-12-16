# Query planner (Phase 2)

    python -m planner "What is the highest salinity recorded anywhere in the dataset?"

Question to typed plan to SQL to result. No LLM, no network, no API key. It reads
the database through the read-only role (`FLOATCHAT_RO_DATABASE_URL` in `.env`, see `db/README.md`).

## Files

| File | Role |
|---|---|
| `planner/plan.py` | Typed Pydantic plans and results; every choice is a fixed list |
| `planner/rules.py` | The rule-based planner; app commands go through `core.query_engine.parse_query` |
| `planner/declines.py` | Decline rules, for wording (`check_text`) and for typed plans (`check_plan`) |
| `planner/interface.py` | Optional planner hook: an LLM planner, or a mock, plugs in here |
| `planner/execute.py` | Runs a plan; applies the minimum-data rules |
| `db/queries.py` | All SQL, parameterized, on the views `v_profiles`, `v_levels`, `v_surface` |
| `db/regions.py` | The one set of region boxes |

QC, data mode and the 10 dbar surface rule live only in the views.

## Routes

- `data`: run SQL. A plan holds a `DataPlan`, or a `UiCommand` for app commands such as
  "show float 1900122" (the app shows it; no query runs).
- `text`: a descriptive question ("find profiles with low salinity ..."). The plan carries the
  retrieval query. **Phase 2 does not run retrieval and does not wire it into `app.py`.**
- `both`: a number plus an explanation. Returns the data result and the retrieval query.
- `decline`: not answered, with a code and a reason.

## Operations

| Operation | Meaning |
|---|---|
| `mean`, `min`, `max` | Over good levels (all, a dbar range, the surface value, or the deepest value), or over a profile field (`date`, `cycle`). Min and max can return the profile ID. |
| `count` | Profiles or floats, optionally above or below a surface threshold or reaching deeper than a pressure, or the float with the most (or fewest) profiles. |
| `compare` | Two regions (a minus b), two cycles of one float (to minus from), or surface vs deepest of one profile (surface minus deepest). |
| `depth_profile` | Mean per depth bin, or the first level below or above a value in one profile. |
| `anomaly` | A robust z-score for one profile (below). |

Variables: pressure (dbar), temperature (°C), salinity (PSU). Pressure is only for min and max.
A depth range is in dbar, never metres.

## Every condition is applied, or the question is declined

`planner/coverage.py` checks, word by word, that the data clause of a question is fully
accounted for by the plan. A leftover word (a data mode, "since", "not", a second float, a
latitude, a grouping by year) declines the question and is named in the reason. It is an
allow list, so unfamiliar but harmless wording can be declined; that is the intended trade.

Pressure limits that map exactly: "top / upper N dbar" (0 to N, inclusive), "between A and
B dbar" (inclusive), "deeper than / below N dbar" (strictly greater), "shallower than N
dbar" (strictly less). On counts only "deeper than N dbar" is supported ("has a good level
deeper than N").

A leading definition clause ("What is PSAL, and ...") is set aside; the plan's route is
then `both`.

## Result

Every data result has `value`, `unit` (dbar, °C, PSU, profiles, floats, cycle, z-score),
`date_range` (earliest and latest good profile date), `n_profiles` and a `status`:
`ok`, `not_enough_data` or `no_match`.

**Minimum data.** Region, float and dataset aggregates (mean, min, max, compare, depth profile)
need at least `MIN_PROFILES = 5` matching profiles; otherwise the status is `not_enough_data`
and no value is returned. A named profile (float and cycle) needs 1. Counts have no minimum: a
count of zero is an answer. None of the 25 numeric benchmark questions is affected (the smallest
aggregate is q25 with 246 profiles; q24 counts 12).

**`no_match` messages** say what was searched (operation, variable, level, region box, float, year,
good-QC values only) and the number of matching profiles. When a region and a year return nothing,
the message also lists the profiles per year in that region (also in `detail.profiles_per_year`).
Example: the Arabian Sea in 2010 has none because the dataset has no profiles dated 2010 to 2022.

## Anomaly

For one profile, a depth bin and a region, the score is

    z = (x - median) / (1.4826 * MAD)

- `x` is the profile's mean in the bin (low <= pressure < high).
- The median and MAD come from the **other** profiles in the same region, the same calendar
  month (all years) and the same depth bin. Each profile counts once, by its bin mean.
- Depth bins (dbar): 0-10, 10-50, 50-100, 100-200, 200-500, 500-1000, 1000-2000.
- The region is the one given, or the only region box that contains the profile.
- **Minimum sample: 30 baseline profiles** (`ANOMALY_MIN_SAMPLE`). Fewer, or a MAD of 0, gives
  `not_enough_data`.
- **Threshold: |z| > 3.5 flags an anomaly** (`ANOMALY_THRESHOLD`). Every anomaly result names it
  in `rule` and in `detail.threshold`, with `detail.is_anomaly`. 3.5 is the usual cut-off for
  the modified z-score (Iglewicz and Hoaglin); with the 1.4826 scale used here the two forms
  are the same number.

## Regions

Defined once in `db/regions.py`; bounds are inclusive and use only profiles with good position QC.

| Region | Latitude | Longitude | Note |
|---|---|---|---|
| `arabian_sea` | 5 to 25 N | 60 to 75 E | The app's classifier uses 50 E (KI-15). |
| `bay_of_bengal` | 5 to 25 N | 80 to 100 E | |
| `sri_lanka` | 5 to 15 N | 75 to 85 E | Overlaps the Bay of Bengal at 80 to 85 E. |
| `maldives` | 1 S to 8 N | 72 to 74 E | Overlaps the Arabian Sea at 5 to 8 N. |

**Overlaps.** A comparison of two regions reports `boxes_overlap` and `shared_profiles` (profiles
that contribute to both means). Shared profiles count in each mean and once in `n_profiles`, and
the result message says so. Nothing is double-counted silently.

## Declines

| Code | When |
|---|---|
| `unsupported_variable` | Oxygen, chlorophyll, nitrate and similar. Only pressure, temperature and salinity exist. |
| `unknown_region` | A place that is not one of the four boxes (the North Pacific, the Gulf of Aden, "the Indian Ocean"). |
| `outside_coverage` | A year before the first or after the last good profile date. |
| `unknown_float`, `unknown_cycle` | Checked against the database; never replaced by another float. |
| `ambiguous` | A vague word with no number (warm, high, recent), no variable, no scope, a depth in metres, two variables, or a depth range that is not one of the anomaly bins. The reason says what is missing. |
| `unsupported_operation` | Forecasts, causes, or anything outside the seven operations. |

## Optional LLM planner

Off by default (`python -m answering --llm-planner "..."`). The rules always run first.
`planner/llm.py` is asked only when they decline as `ambiguous` or
`unsupported_operation`, so it cannot change an answer the rules give. It may return a
data plan only; the plan passes the same types, data checks and SQL as a rule plan, plus
`planner/guard.py`, which rejects a plan that drops or invents a number, year, month,
region or float, or a question with a condition a plan cannot express. It also rejects a
plan whose operation or variable differs from what the rules would use, and any plan where
the rules cannot tell the operation. **It does not check the level, what is counted
(profiles or floats), most or fewest, or the order of a comparison**, so an LLM plan can
still give a wrong number. Tests use a mock; nothing in `planner/` imports LLM code.

## Known limits

- The rule-based planner reads English patterns, not free language; unusual phrasing is declined
  as ambiguous rather than guessed.
- The `text` and `both` routes only return the retrieval query.
- `core/region_classifier.py` and the app still use their own boxes until Phase 5.
