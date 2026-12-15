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

# Phase 3: text corpus and retrieval

No API key and no Gemini call. PyTorch is blocked on this machine, so `rag3/`
never imports torch, transformers or sentence-transformers (a test checks this).
Models run on ONNX Runtime only. The existing `rag/chroma_db` index is untouched.

## Setup (network needed once)

    .venv\Scripts\python -m rag3.models fetch tokenizers   # all-MiniLM-L6-v2 and cross-encoder tokenizers
    .venv\Scripts\python -m rag3.corpus build              # data/text_corpus/chunks.jsonl + manifest.json
    .venv\Scripts\python -m rag3.corpus check              # rebuild, compare with the committed hash
    .venv\Scripts\python -m unittest tests.test_rag3_corpus

The corpus build needs `docs/reference/*.pdf` (`python scripts/download_reference.py`)
and `pdftotext` (Poppler) on PATH. `models/MANIFEST.json` pins each model's
repository, revision, licence and file SHA-256.

## Chunking is frozen

Frozen corpus hash: `de49f357b7aa28bfcd6362297a1af0d0536efd051b53bebebc74110fc9799332`
(2,830 chunks: user's manual 499, QC manual 375, profile summaries 1,956).
`tests/test_rag3_corpus.py` fails if `python -m rag3.corpus check` reports another hash.

Chunk size (200 tokens), overlap (30), the section rules and the tokenizer are
**not tuning parameters**. They are fixed in `rag3/chunking.py` and recorded with
a corpus hash in `data/text_corpus/manifest.json`. **If chunking changes in any
way, every chunk ID changes and all relevance labels must be re-reviewed.**

Rules in short: tokens are counted with the all-MiniLM-L6-v2 tokenizer; header
(`<document> > <section>`) plus body are packed to at most 200 tokens (hard limit
254, the model's 256 minus [CLS] and [SEP]); chunks never cross a section heading;
the next chunk repeats the previous chunk's trailing whole paragraphs or sentences
up to 30 tokens; pages from the first table-of-contents page to the first section
heading (contents, version history) are dropped; two image-only flowchart pages of
the QC manual (59, 70) are transcribed by hand in `rag3/figures.json`; chunk ID is
`<source>:p<page>:s<section>:<index>:<sha8 of text>` and `profile:<float>_<cycle>`
for profile summaries. Manual text is not committed (the QC manual states no
licence); only IDs and hashes are.

Profile summaries are rebuilt from `views/data/raw/*.nc` with the QC rules above,
levels sorted by pressure, one chunk per profile (all 1,956), including profiles
with no good levels. They replace the v1 summaries in `rag/documents.pkl` (1,882
documents, some text garbled), which are not used.

## Retrievers (stage 2)

    .venv\Scripts\python -m rag3.models fetch all     # ONNX models, SHA-256 checked against models/MANIFEST.json
    .venv\Scripts\python -m rag3.index build          # embed all chunks (about 1 minute)
    .venv\Scripts\python -m unittest tests.test_rag3_retrievers

`rag3/retrievers.py`: `dense` (exact brute-force cosine over all vectors),
`bm25` (Okapi, k1 1.5, b 0.75, fixed), `hybrid` (BM25 and dense, top 30 each,
Reciprocal Rank Fusion k = 60) and `hybrid_rerank` (hybrid top 30 re-scored by the
cross-encoder; best 5 is the headline, best 8 is also reported, and the top 5 is a
prefix of the top 8). Ties are broken by corpus order, so results repeat exactly.
Models: all-MiniLM-L6-v2 and cross-encoder/ms-marco-MiniLM-L6-v2, both Apache-2.0,
ONNX Runtime on CPU (4 threads), pinned in `models/MANIFEST.json`.
The embedding model keeps at most 256 tokens; the cross-encoder 512 for query and chunk.
