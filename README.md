# FloatChat-RAG 🌊

## Retrieval-Augmented Ocean Intelligence Assistant

FloatChat-RAG is an AI-powered ocean intelligence platform that transforms ARGO oceanographic measurements into explainable scientific insights using Retrieval-Augmented Generation (RAG), semantic search, and large language models.

Developed for the Neural Nexus AI/ML Hackathon 2026.

---

> **Status:** a prototype. Much of the description below is of the first version. See
> [Known limitations](#️-known-limitations) before relying on any answer.

## 🚀 Problem Statement

Oceanographic datasets contain thousands of profiles and hundreds of thousands of measurements.

Challenges include:

* Scientific NetCDF data formats
* Large-scale multidimensional measurements
* Difficult manual exploration
* Limited accessibility for non-domain experts

As a result, valuable oceanographic information remains difficult to discover and interpret.

---

## 💡 Solution

FloatChat-RAG combines:

* Ocean data analytics
* Scientific intelligence
* Vector databases
* Semantic search
* Large Language Models

to enable natural language interaction with ARGO ocean data.

Users can ask:

* What was the temperature at the deepest level of float 1902669, cycle 3? (tested; data path)
* What is a float cycle in the Argo sense? (tested as the first half of a mixed question; concept path, from the manuals)

See [Example Questions](#-example-questions) for how each was tested.

---

## 🧠 RAG Architecture

User Question
↓
Sentence Transformer Embeddings
↓
ChromaDB Vector Search
↓
Top-K Ocean Profiles
↓
Retrieved Evidence
↓
Gemini
↓
Scientific Explanation

---
```mermaid
flowchart TD

    A[🌊 ARGO NetCDF Files] --> B[Data Processing Pipeline]

    B --> C[Profiles Dataset]
    B --> D[Measurements Dataset]

    C --> E[Scientific Intelligence Layer]
    D --> E

    E --> F[Thermocline Detection]
    E --> G[Gradient Analysis]
    E --> H[Anomaly Detection]
    E --> I[Region Classification]

    C --> J[Document Generation]

    J --> K[Scientific Ocean Documents]

    K --> L[Sentence Transformers<br/>all-MiniLM-L6-v2]

    L --> M[Embeddings]

    M --> N[(ChromaDB Vector Database)]

    O[User Question] --> P[FloatChat Assistant]

    P --> Q[Semantic Retrieval]

    N --> Q

    Q --> R[Top-K Relevant Profiles]

    R --> S[Retrieved Evidence]

    S --> T[Gemini]

    T --> U[Scientific Reasoning]

    U --> V[Explainable Ocean Intelligence]

    V --> W[Streamlit Dashboard]

    W --> X[Retrieved Profiles]
    W --> Y[Similarity Scores]
    W --> Z[Evidence Viewer]
    W --> AA[Scientific Explanation]
```


## 🔥 Key Innovation

FloatChat-RAG does not generate answers directly.

Instead it:

1. Retrieves relevant ocean profiles
2. Shows retrieval evidence
3. Displays similarity scores
4. Generates scientific reasoning grounded in retrieved data

This creates an Explainable AI workflow.

---

## ⚙️ System Architecture

FloatChat follows a multi-layer architecture:

Data Ingestion
↓
Query Intelligence
↓
Scientific Intelligence
↓
Analytics Layer
↓
RAG Retrieval Layer
↓
Gemini Scientific Reasoning
↓
Visualization & Insights

---

## 🌊 Core Features

### Ocean Analytics

* ARGO trajectory visualization
* Temperature profile exploration
* Salinity profile exploration
* Cycle comparisons
* Regional analysis
* Heatmaps and trends

### Scientific Intelligence

* Thermocline detection
* Temperature gradient analysis
* Surface vs deep summaries
* Profile quality indicators
* Depth-band summaries
* Ocean anomaly identification

### Query Intelligence

* Natural language querying
* Intent detection
* Entity extraction
* Query explanation
* Guided prompts

### RAG Assistant

* ChromaDB vector database
* Sentence Transformer embeddings
* Semantic profile retrieval
* Similarity scoring
* Retrieved evidence display
* Gemini-powered scientific reasoning
* Explainable AI workflow

---

## 📊 Dataset Summary

Source:

* ARGO Global Data Repository

Coverage:

* Indian Ocean ARGO Floats

Dataset Statistics:

* 25 ARGO float files
* 1,882 ocean profiles
* 138,190 measurements
* Temperature observations
* Salinity observations
* Pressure-depth measurements

---

## ⚙️ Data Processing Pipeline

### Step 1: NetCDF Parsing

Extract:

* Pressure (PRES)
* Temperature (TEMP)
* Salinity (PSAL)
* Latitude
* Longitude
* Profile date
* Cycle number

### Step 2: Data Cleaning

Validation rules:

* Pressure: 0–2500 dbar
* Temperature: -2°C to 40°C
* Salinity: 0–50 PSU

### Step 3: Structured Storage

Profiles Dataset

* float_id
* cycle_number
* latitude
* longitude
* profile_date
* n_levels

Measurements Dataset

* float_id
* cycle_number
* pressure
* temperature
* salinity

### Step 4: Vector Database Creation

Profiles are converted into scientific documents and embedded using:

* Sentence Transformers (all-MiniLM-L6-v2)

Stored in:

* ChromaDB

for semantic retrieval.

---

## 🛠️ Tech Stack

### AI / ML

* Gemini (model set by `GEMINI_MODEL`, see `config.py`)
* ChromaDB
* Sentence Transformers
* Retrieval-Augmented Generation (RAG)

### Data Processing

* Python
* Pandas
* NumPy
* Xarray
* NetCDF4
* PyArrow

### Visualization

* Plotly
* Matplotlib

### Frontend

* Streamlit

---

## 📦 Project Structure

```text
FloatChat/
│
├── app.py
│
├── rag/
│   ├── create_vector_db.py
│   ├── retrieve.py
│   └── gemini_rag.py
│
├── core/
├── components/
├── views/
├── data/
└── requirements.txt
```

---

## ▶️ Running the Application

Python 3.13, Docker, and Poppler or Xpdf's `pdftotext` on PATH.

### Install

```bash
python -m venv --system-site-packages .venv
.venv\Scripts\python -m pip install -r docker/requirements-ci.txt     # use .venv/bin/python on Linux and macOS
.venv\Scripts\python scripts/download_reference.py                     # the two Argo manuals (not in git)
.venv\Scripts\python -m rag3.models fetch all                          # pinned ONNX models (not in git)
.venv\Scripts\python -m rag3.corpus build                              # text corpus (not in git)
.venv\Scripts\python -m rag3.index build                               # search index
```

The committed corpus was built with `pdftotext` 4.00 (Xpdf). Other versions can give different chunks
(Poppler 25.03 does), and then the evaluation labels no longer match. Check with
`python -m rag3.corpus check`.

### Database

```bash
copy .env.example .env          # set both passwords
docker compose up -d --wait     # Postgres on 127.0.0.1:5433
python -m db.ingest             # load views/data/raw
```

### API token

`POST /answer` and `GET /version` need a bearer token; `GET /health` is open and returns only a status and
the LLM mode. Set `FLOATCHAT_API_TOKEN` in the environment of both the API and Streamlit (a line in
`.env` is not read). **It is not the Gemini key.** Never reuse `GEMINI_API_KEY` for it: make up a
separate random value, for example:

```bash
export FLOATCHAT_API_TOKEN=$(python -c "import secrets; print(secrets.token_urlsafe(32))")
# PowerShell: $env:FLOATCHAT_API_TOKEN = python -c "import secrets; print(secrets.token_urlsafe(32))"
curl -H "Authorization: Bearer $FLOATCHAT_API_TOKEN" http://127.0.0.1:8100/version
```

After 5 failed token checks in 60 s, a client gets 429 `auth_rate_limited` with `Retry-After`, even with
the right token, until the failures age out (`FLOATCHAT_AUTH_FAIL_LIMIT`, `FLOATCHAT_AUTH_FAIL_WINDOW`).
Clients are told apart by address; `--no-proxy-headers` stops a caller from faking it.

The API's `/docs` page and `/openapi.json` are off by default. `FLOATCHAT_DOCS=on` turns both on, without
a token.

Use the same value in every terminal that needs it. Without a token the two endpoints answer 503
`auth_not_configured`; with a wrong one, 401 `unauthorized`; and the Streamlit app sends nothing.

### API and Streamlit (8100 and 8501)

Run these with the virtual environment active. Port 8100 is used because 8000 is often taken.

```bash
python -m uvicorn api.app:app --port 8100 --no-proxy-headers
# in a second terminal (PowerShell: $env:FLOATCHAT_API_URL="http://127.0.0.1:8100")
FLOATCHAT_API_URL=http://127.0.0.1:8100 python -m streamlit run app.py --server.address 127.0.0.1 --server.port 8501
```

The default for `FLOATCHAT_API_URL` is `http://127.0.0.1:8100`; set it only if the API is elsewhere.
The app sends the token to whatever answers at that address.

The API has `POST /answer`, `GET /health` and `GET /version`. `POST /answer` allows 10 requests per 60 s
per client (`FLOATCHAT_RATE_LIMIT`, `FLOATCHAT_RATE_WINDOW`). Answered and partial results are cached in
memory for 3600 s, up to 256 entries (`FLOATCHAT_CACHE_TTL`, 0 switches it off; `FLOATCHAT_CACHE_SIZE`).
The cache key includes a fingerprint of the database, so a cached answer is not returned after the data
changes. Request logs hold the question's length and a hash, never its text.

### Everything in Docker

After the model, corpus and index steps above (they are mounted into the container, not copied into the
image):

```bash
# FLOATCHAT_API_TOKEN must already be set in this shell; the stack has no default token
docker compose -f docker-compose.stack.yml up -d --build --wait    # http://127.0.0.1:8501
docker compose -f docker-compose.stack.yml down -v                 # removes this stack's containers and data
```

The stack has its own database and volume, separate from the development database above. It uses the
mock model and passes no Gemini key to any container. The images and build cache need several GB of disk.

### Mock by default, and live mode

The language model is a **mock** unless live mode is asked for: answer text is then a placeholder, while
retrieval and data values are real. For live answers, run the API outside Docker with `FLOATCHAT_LLM=live`
set in the process environment and `GEMINI_API_KEY` in the environment or `.env`. A key alone, or
`FLOATCHAT_LLM` in `.env`, does not switch it on. Every live question is billed.

### Tests

```bash
docker compose up -d --wait                       # without the database, database tests are skipped
python -m unittest discover -s tests -t .
python scripts/scan_secrets.py                    # tracked files and git history
```

No test calls Gemini. CI (`.github/workflows/ci.yml`) runs the suite against a Postgres service with the
mock model; it does not build the text corpus, so the tests that need the corpus or index are skipped
there. Its secret scan allows one revoked key in the history (KI-01), by its hash, and nothing else.

---

## ⚠️ Known limitations

What the evaluations in `eval/README.md` support is narrow. They do not show that answers are correct.

- **Mixed questions get almost no data answers.** On the 12 v2 mixed questions (live run, graded by hand)
  none was fully correct, 5 were partly correct, 4 were wrongly declined, and 3 were declined as designed,
  2 of them for the wrong reason (`deploy/README.md`). On the 20 fresh planner questions, 4 were correct, 1 was a wrong number with no warning,
  7 were wrongly declined and 8 declined by design.
- **The answer checks have a blind spot.** They check that every sentence has a citation and every number
  is in a cited source. They cannot tell that a right number is attached to the wrong claim, or that a
  statement without a number is false. A passed answer can be wrong.
- **Evaluation labels are AI-checked.** A person has spot-checked only 10 of the 75 labelled questions.
- **The rate limit is held in memory**, per process, and resets on restart. Behind Streamlit, all users
  share one client address and so one limit.
- **No HTTPS yet.** Everything, the token included, travels as plain HTTP. The Docker stack publishes
  its ports on 127.0.0.1 only; keep it that way until TLS is in front of it.
- **One shared token** for every user, with no expiry, rotation or per-user record.
- **The failed-attempt limit is per address and in memory.** Clients behind one address share it, so one
  caller's bad tokens can lock out the others there; a restart clears it. `GET /health` is open.
- **Old Streamlit visuals were removed** from the Assistant page when it moved to the API: temperature
  and salinity plots of the top profile, the map and highlight cards, the debug table and similarity
  distances.
- **The local Python environment changed outside this project.** On 2026-12-16 at 18:52 packages
  (including `fastapi` 0.168.1 and `opentelemetry-api` 1.46.1) were installed into the user-wide Python,
  which `.venv` also reads; `chromadb` then failed to import. `.venv` pins `fastapi==0.135.1` and
  `opentelemetry-api==1.42.1`. What installed them is not known.
- **A key was committed to git history** (KI-01). The owner reports it revoked and deleted; the string is still
  in the history.
- The other open issues are in `docs/known_issues.md` and `docs/phase4.md`.

---

## 📈 Example RAG Workflow

The first version of this project answered from ChromaDB profile search and Gemini. The application now
routes a question to the manuals (hybrid search and reranker) or to SQL over the database, or both, and
declines when it cannot apply every condition. The sections above the running instructions describe the
first version where they mention ChromaDB.

---

## 🚀 Future Work

* Region-aware retrieval
* Ocean knowledge graph integration
* Hybrid search (keyword + vector)
* Multi-turn conversational memory
* Advanced anomaly detection
* Ocean research copilot
* BGC float integration

---

## 🏁 Conclusion

FloatChat-RAG transforms large-scale oceanographic measurements into explainable scientific intelligence through semantic retrieval, vector search, and AI-powered reasoning.

### Final Statement

"From raw ocean measurements to explainable ocean intelligence."

---

## First version (archived)

The Phase 6 evaluation supersedes these old results: see the [evaluation README](eval/README.md).

`rag/create_documents.py`, named in the first version's project structure, is from the first version; the document builder in the repository is `rag/build_documents.py`.

### Architecture diagram

This diagram describes the first version (ChromaDB profile search and Gemini), not the current system.

<img width="1536" height="1024" alt="ChatGPT Image Jul 4, 2026, 09_50_10 PM" src="https://github.com/user-attachments/assets/1acad9b9-10d1-4541-bf71-2fd2676bfe26" />

### System workflow

This workflow image describes the first version, not the current system.

<img width="1536" height="1024" alt="ChatGPT Image Jul 4, 2026, 10_20_13 PM" src="https://github.com/user-attachments/assets/bc9ae168-2826-4099-887c-2b803ac140a5" />

### 📈 Example answer

Question:

```text
Which profiles indicate deep ocean conditions?
```

Retrieved Profiles:

```text
1902676_9
1902674_63
1902677_46
```

Scientific Explanation:

```text
All profiles indicate deep ocean conditions due to
maximum observed pressures near 2000 dbar,
corresponding to depths of approximately 2000 meters.
```

### 🏆 Research Contributions

FloatChat-RAG contributes a Retrieval-Augmented Ocean Intelligence
framework for scientific exploration of ARGO oceanographic observations.

#### Key Contributions

-   Developed a **Retrieval-Augmented Generation (RAG)** pipeline for
    oceanographic datasets using semantic search.
-   Integrated **Sentence Transformers** with **ChromaDB** to enable
    efficient retrieval across **1,882 ARGO profiles**.
-   Designed a **metadata-aware retrieval strategy** combining vector
    similarity with oceanographic metadata such as region, cycle number,
    float ID, and profile location.
-   Built an **Explainable AI workflow**, where every generated
    explanation is grounded in retrieved scientific evidence rather than
    hallucinated responses.
-   Developed an interactive **Ocean Intelligence Dashboard** featuring:
    -   Temperature vs Depth visualization
    -   Salinity vs Depth visualization
    -   Retrieved Float Location Mapping
    -   Ocean Profile Highlights
    -   Scientific reasoning powered by Gemini 2.5 Flash
-   Created a scalable pipeline for processing **NetCDF oceanographic
    datasets** into structured documents suitable for semantic
    retrieval.

### 📊 Experimental Results

#### Dataset Statistics

  Metric                                                                 Value
  --------------------- ------------------------------------------------------
  ARGO Float Files                                                      **25**
  Ocean Profiles                                                     **1,882**
  Ocean Measurements                                              **138,190+**
  Geographic Coverage                                         **Indian Ocean**
  Variables               Temperature, Salinity, Pressure, Latitude, Longitude
  Embedding Model                                             all-MiniLM-L6-v2
  Vector Database                                                     ChromaDB
  LLM                                                         Gemini 2.5 Flash

#### Example Retrieval

##### User Query

``` text
Show the deepest ocean profile
```

##### Retrieved Profile

``` text
Float ID        : 1902670
Cycle           : 60
Maximum Depth   : 2028.0 m
Region          : Near Sri Lanka, Northern Indian Ocean
```

##### Scientific Explanation

> The retrieved profile represents the deepest observed ocean conditions
> among the retrieved candidates, reaching approximately **2028
> meters**. Temperature decreases significantly with depth, while
> salinity remains relatively stable, reflecting characteristics of
> deep-water masses within the Northern Indian Ocean.

##### Generated Visualizations

-   Temperature vs Depth Profile
-   Salinity vs Depth Profile
-   Float Location Map
-   Ocean Profile Highlights
-   Scientific Reasoning Panel

### 🚀 Performance Highlights

Although FloatChat-RAG is primarily a scientific exploration platform
rather than a predictive model, its architecture demonstrates efficient
semantic retrieval over large-scale oceanographic datasets.

  Component            Implementation
  -------------------- --------------------------------
  Embedding Model      all-MiniLM-L6-v2
  Vector Search        ChromaDB
  Retrieval Strategy   Metadata + Semantic Similarity
  Reasoning Engine     Gemini 2.5 Flash
  Data Processing      NetCDF → Scientific Documents
  Visualization        Streamlit + Plotly

### 🌟 Novelty Highlights

Unlike conventional chatbot-based assistants, FloatChat-RAG introduces
an **evidence-grounded scientific retrieval workflow** specifically
designed for oceanographic data.

#### Novel Aspects

-   Retrieval-Augmented Generation applied to ARGO ocean observations.
-   Semantic search across scientific profiles instead of keyword-based
    retrieval.
-   Metadata-aware retrieval incorporating oceanographic attributes.
-   Explainable scientific reasoning backed by retrieved evidence.
-   Integrated scientific visualization within the conversational
    workflow.
-   Interactive ocean intelligence dashboard combining retrieval,
    analytics, and AI reasoning.

### 🔬 Research Significance

FloatChat-RAG demonstrates how Retrieval-Augmented Generation can
support scientific discovery by bridging structured oceanographic
datasets with large language models.

#### Potential Applications

-   Marine Research
-   Climate Change Analysis
-   Ocean Monitoring
-   Educational Platforms
-   Environmental Intelligence
-   Decision Support Systems

### 💬 Example Questions

These two work in the current system (not the first version). Both were answered in the evaluation
([evaluation README](eval/README.md)). With the default mock model the data value and the retrieved
passages are real, and the answer text is a placeholder.

| Question | Path | Tested |
|---|---|---|
| What was the temperature at the deepest level of float 1902669, cycle 3? | data: rule planner, then SQL | Tested: answered with the correct value by the planner and router runs (question `n04`). |
| What is a float cycle in the Argo sense? | concept: search of the manuals | Tested: answered in the live run as the first half of mixed question `n2c06`, not as a question on its own. |

### Screenshots

<img width="1024" height="557" alt="image" src="https://github.com/user-attachments/assets/d08ae62a-f942-464e-a1f6-21867a8cb9b2" />


<img width="1024" height="713" alt="image" src="https://github.com/user-attachments/assets/d516faf0-b287-450d-b367-2fb259868226" />


<img width="1024" height="430" alt="image" src="https://github.com/user-attachments/assets/ee71e9b8-f918-47a6-9e10-3130efb3b9c3" />


<img width="1024" height="540" alt="image" src="https://github.com/user-attachments/assets/7f434145-bc26-44b1-b3a2-501528fd5a94" />


<img width="1024" height="540" alt="image" src="https://github.com/user-attachments/assets/f3dacb63-1b14-456a-965b-462c7cfc281e" />


<img width="1024" height="574" alt="image" src="https://github.com/user-attachments/assets/354d17a9-905d-4de7-b20c-8cb2db444c32" />


<img width="1024" height="589" alt="image" src="https://github.com/user-attachments/assets/74077aef-e002-4420-a6f7-d59c43d370b0" />

### 🏁 Conclusion

FloatChat-RAG transforms large-scale oceanographic measurements into explainable scientific intelligence through semantic retrieval, vector search, and AI-powered reasoning.

#### Final Statement

"From raw ocean measurements to explainable ocean intelligence."
