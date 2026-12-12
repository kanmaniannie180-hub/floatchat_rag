# Benchmark (Phase 0: 50 questions)

| Category | Count | Reference |
|---|---|---|
| numeric | 25 | value computed from raw NetCDF |
| retrieval | 15 | full set of relevant profile IDs |
| parser | 5 | expected parser fields |
| unanswerable | 5 | the system should decline |

## Setup

    python -m venv --system-site-packages .venv
    .venv\Scripts\python -m pip install -r requirements.txt -r eval/requirements.txt

## Run

    python eval/reference.py         # rebuild questions.jsonl
    python eval/record_baseline.py   # parser and retrieval only
    python -m unittest discover -s tests -t .   # mocked; no key needed

No API key is needed and no Gemini call is made. Generated answers are not part
of the Phase 0 baseline.

## Reference rules

- Source: `views/data/raw/*.nc`, all 1,956 profiles.
- `DATA_MODE` R uses raw variables; A and D use `*_ADJUSTED`.
- Only QC flags 1 and 2 are kept, for values, position and date.
- A level needs good pressure. Temperature and salinity are filtered separately.
- **Surface rule:** a surface value is the shallowest good level **at 10 dbar or
  shallower**. A profile with no such level has no surface value: it is left out
  of surface means, counts and retrieval criteria. Temperature and salinity are
  checked separately. The limit is `SURFACE_LIMIT` in `reference.py`.
- "Deepest" is the deepest good level for that variable.
- Means are unweighted over levels.
- Region boxes are listed in `reference.py`.

The app's data differs from these rules (see `docs/known_issues.md`, KI-04 to
KI-06), so some v1 errors come from the data rather than the answer.

## Baseline

`results/baseline_v1.jsonl` holds parser output, retrieved IDs, latency and
errors. It has no generated answers.

- Parser: 3 of 5 pass (q43 and q45 fail).
- Retrieval: mean precision@5 over 15 questions ranged from 0.49 to 0.55 across three runs; q39 returns nothing (the app crashes).
- Retrieved IDs vary between runs (KI-09), so this file is one sample.
  Compare precision, not exact IDs.

Scoring is not automated yet.
