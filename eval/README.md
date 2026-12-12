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

    python eval/reference.py                        # rebuild questions.jsonl
    python eval/record_baseline.py --retrieval-only # no Gemini calls
    $env:GEMINI_API_KEY = "..."                     # PowerShell
    python eval/record_baseline.py                  # 45 Gemini calls

`GEMINI_MODEL` overrides the model set in `config.py`.

## Reference rules

- Source: `views/data/raw/*.nc`, all 1,956 profiles.
- `DATA_MODE` R uses raw variables; A and D use `*_ADJUSTED`.
- Only QC flags 1 and 2 are kept, for values, position and date.
- A level needs good pressure. Temperature and salinity are filtered separately.
- "Surface" is the shallowest good level, whatever its pressure.
- Means are unweighted over levels.
- Region boxes are listed in `reference.py`.

The app's data differs from these rules (see `docs/known_issues.md`, KI-04 to
KI-06), so some v1 errors come from the data rather than the answer.

## Baseline

`results/baseline_v1_retrieval.jsonl` holds parser output and retrieved IDs.
It has no LLM answers.

- Parser: 3 of 5 pass (q43 and q45 fail).
- Retrieval: mean precision@5 is 0.52 over 15 questions; q39 crashes.
- Retrieved IDs vary between runs (KI-09), so this file is one sample.
  Compare precision, not exact IDs.

No automatic scoring of answers yet.
