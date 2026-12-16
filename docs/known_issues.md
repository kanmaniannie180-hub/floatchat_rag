# Known issues

Found in the review before Phase 0. All are open unless marked otherwise.
Line numbers refer to the `phase-0` branch.

## Security

### KI-01 API keys exposed in git history (critical)
Google API keys are in earlier versions of `rag/gemini_rag.py` and
`rag/run_tests.py`, including the commit tagged `v1-baseline`. A further key was
hardcoded in an uncommitted copy of `rag/gemini_rag.py`. Phase 0 removes the key
from the current files only. **Every exposed key must be revoked.**

**Full-history scan (2026-12-15, `git rev-list --all`, 15 commits, all branches,
tags and `origin/main`; pattern `AIza` + 35 key characters; values not recorded).**
Exactly one distinct key string is present, in 5 commits, all of which are
reachable from `main` and `origin/main` (so it is on the remote) and therefore
from every branch. The current working tree, including ignored files, has none.

| Commit | Date | File | First 4 chars (all Google keys start `AIza`) |
|---|---|---|---|
| 0c66c96 | 2026-06-22 | rag/gemini_rag.py, rag/run_tests.py | AIza |
| 544eb4a | 2026-06-22 | rag/gemini_rag.py, rag/run_tests.py | AIza |
| 7c16796 | 2026-06-22 | rag/gemini_rag.py, rag/run_tests.py | AIza |
| 7460e2b | 2026-07-04 | rag/run_tests.py | AIza |
| 1ce8a92 | 2026-07-04 | rag/run_tests.py (merge; tagged `v1-baseline`) | AIza |

Tag `v1-baseline` (1ce8a92) contains it. Commits from `d666300` (Phase 0) onward,
including `phase-0`, `phase-1` and `phase-2`, do not contain it in their trees but
still contain it in their history. The scan found only one key string, so any
separate key that existed only in the uncommitted copy was never committed (it
cannot be confirmed here). History has not been rewritten;
revoking the key is the fix, and a rewrite would not remove copies already on
GitHub.

### KI-02 No limits on LLM calls
The question box has no length limit or rate limit (`views/assistant.py`).

### KI-03 Pickle files are trusted
`rag/create_vector_db.py` unpickles `rag/*.pkl`. A tampered file can run code.

## Data

### KI-04 Ingestion drops QC flags and data mode
`parse_all.py` reads only raw `PRES`, `TEMP`, `PSAL`. It ignores `*_QC`,
`*_ADJUSTED` and `DATA_MODE`, so levels flagged bad reach the app.

### KI-05 Range filter removes whole levels and keeps bad values
`core/data_loader.py` drops a level if any one variable is out of range, and
keeps flagged-bad values that fall inside the range.

### KI-06 Profiles with fewer than 10 levels are skipped
The raw files hold 1,956 profiles; the processed data holds 1,882.

### KI-07 Ingestion paths depend on the current folder
`parse_all.py` uses `data/raw`, but the files are in `views/data/raw`.

### KI-08 Pressure is labelled as depth in meters
Documents and some UI text call dbar values "meters".

### KI-30 Ingestion drops values outside the file's valid range
`db/ingest.py` reads with netCDF4, which masks values below `valid_min`, even when their QC
flag is good. One level is affected: float 1902670, cycle 12, pressure -0.1 dbar (`valid_min`
0). The database's surface value for that profile therefore differs from the reference rules
(29.033 against 29.024 °C). Found in Phase 3b; not fixed.

## Retrieval

### KI-09 Retrieval results change between runs
The same query on the same database returns different profiles in different
processes. Over four runs of the 45 non-parser questions, recall@5 against exact
search was 0.80 to 0.84. The likely cause is that the approximate (HNSW) index
is partly rebuilt from ChromaDB's write-ahead log on each load; this is not
confirmed.

### KI-10 Documents are truncated before embedding
Documents are 390-443 tokens; `all-MiniLM-L6-v2` reads 256.

### KI-11 Dense search only
No keyword search, fusion or reranking; numeric conditions are not applied.

### KI-12 Maldives questions crash
*Fixed in Phase 2: `ask_floatchat` returns "No matching documents." when nothing is retrieved; the planner path treats Maldives as an ordinary region.*

`rag/gemini_rag.py:56` filters on a region no document has, then line 122 reads
the first of zero results (`IndexError`).

### KI-13 Surface and deep values assume sorted rows
`rag/build_documents.py:97-98` takes the first and last rows without sorting.
46 profiles are not in pressure order.

### KI-14 Labels do not discriminate
1,775 of 1,882 documents say "Strong Thermocline Present".

### KI-15 Region boxes and thresholds disagree
*Phase 2 adds one set of boxes, `db/regions.py` (Arabian Sea 60-75 E, the benchmark boxes), used by the planner and SQL. `core/region_classifier.py` and the app are unchanged: the app uses 50 E for the Arabian Sea and adds two regions the benchmark does not have. To be fixed in Phase 5, when the UI moves to the API.*

The Arabian Sea starts at 60°E in `rag/build_documents.py:56` and at 50°E in
`core/region_classifier.py:19`. High salinity is >36 for anomalies and >35.5 for
salinity events.

### KI-16 The LLM is asked to analyse, and citations are not checked
Gemini derives comparisons and trends from document text.

### KI-17 Five unused index folders
Only one of the six folders in `rag/chroma_db` is the live vector segment.

## Query parser

### KI-18 Float IDs are read as cycle numbers
*Fixed in Phase 2 (`core/query_engine.py`).*

"show temperature of float 1900121" gives cycle 1900121 (benchmark q45).

### KI-19 "Show latest temperature profile" is not recognised
*Fixed in Phase 2 (`core/query_engine.py`).*

The UI suggests it, but `core/query_engine.py:84` only matches "latest profile"
(benchmark q43).

### KI-20 Unknown floats are silently replaced
*Fixed in Phase 2 (`core/query_engine.py`).*

"show float 999" shows the float selected in the sidebar.

## User interface

### KI-21 Wrong region labels on the retrieval map
`views/assistant.py:307` assigns labels in retrieval order to rows in table order.

### KI-22 Sample-prompt buttons override typed queries
After a button click, `components/query_panel.py` keeps returning its query.

### KI-23 Debug output shown to users
"Highlight Card Debug" and per-profile values are written to the page.

## Engineering

### KI-24 Tests, CI, Docker and API have since been added; tests do not show answers are correct (2026-12-16; was: "Little test coverage; no CI, Docker or API")
The `test*.py` scripts in the root only print, and break plain `python -m unittest`; use `python -m unittest discover -s tests -t .`. The only real tests are in `tests/`.

### KI-25 Dependencies are unpinned and incomplete
`requirements.txt` omits `xarray` and `netCDF4` (`eval/requirements.txt` lists both). (Updated 2026-12-16; was: "`requirements.txt` omits `xarray`, `netCDF4` and `matplotlib`.")

### KI-26 A retrieval failure takes down every page
No longer true: the assistant page that `app.py` imports does not open ChromaDB. (Updated 2026-12-16; was: "`app.py` imports the assistant, which opens ChromaDB at import.")

### KI-27 README is out of date
It names `create_documents.py`; the file is `build_documents.py`.

### KI-28 PyTorch is blocked on the development machine
A Windows Application Control policy blocks `torch`'s DLLs, so
`sentence-transformers` cannot be imported and `rag/create_vector_db.py` cannot
rebuild the index there. Querying is unaffected (ChromaDB uses ONNX).

### KI-29 Running the app modifies a tracked file
Opening ChromaDB changes `rag/chroma_db/chroma.sqlite3`.

## Present only in the uncommitted v1 working copy (not on `phase-0`)
These were removed by restoring the files to `HEAD`:
`query_embedding` undefined for questions without a region; a debugging `raise`
that hid the RAG error message; `.env` removed from `.gitignore`.
