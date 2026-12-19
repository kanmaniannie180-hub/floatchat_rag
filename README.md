<p align="center">
  <img src="docs/images/banner.svg" alt="FloatChat Intelligence banner" width="100%"/>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.13-3776AB?logo=python&logoColor=white" alt="Python 3.13"/>
  <img src="https://img.shields.io/badge/FastAPI-API-009688?logo=fastapi&logoColor=white" alt="FastAPI"/>
  <img src="https://img.shields.io/badge/Streamlit-UI-FF4B4B?logo=streamlit&logoColor=white" alt="Streamlit"/>
  <img src="https://img.shields.io/badge/PostgreSQL-17-4169E1?logo=postgresql&logoColor=white" alt="PostgreSQL 17"/>
  <img src="https://img.shields.io/badge/ONNX-Runtime-005CED?logo=onnx&logoColor=white" alt="ONNX Runtime"/>
  <img src="https://img.shields.io/badge/Docker-Compose-2496ED?logo=docker&logoColor=white" alt="Docker"/>
  <img src="https://img.shields.io/badge/CI-GitHub%20Actions-2088FF?logo=githubactions&logoColor=white" alt="GitHub Actions"/>
  <img src="https://img.shields.io/badge/tests-222%20passing-2ea44f" alt="222 tests passing"/>
</p>

<h3 align="center">🌊 Ask the ocean a question. Get an answer you can trace back to the data. 🌊</h3>

---

## 📌 Overview

**FloatChat Intelligence** turns raw **Argo float observations** from the Indian Ocean into a question-answering system for scientists, students and analysts.

It combines two engines behind one question box:

- 🔎 **A hybrid retrieval engine** that searches the official **Argo User's Manual** and **Argo Quality Control Manual** to answer *"what does this mean?"* questions.
- 🧮 **A structured query engine** that turns *"what was the value?"* questions into safe, parameterized **SQL** over a validated PostgreSQL database.

Every answer comes with its **evidence**: the manual passages it used, the exact data result, and citations that are checked automatically before the answer is shown.

> 💡 **Design principle:** a number is only shown if it can be traced to the database or a cited source. If the system cannot apply every condition in a question, it says so instead of guessing.

---

## ✨ Highlights

| | Feature | What it does |
|---|---|---|
| 🧭 | **Smart routing** | Sends each question to the manuals, the database, or both, and splits mixed questions into parts |
| 🔎 | **Hybrid search** | BM25 + dense embeddings, fused with Reciprocal Rank Fusion, then reranked by a cross-encoder |
| 🧮 | **Typed query plans** | Questions become validated `QueryPlan` objects before any SQL runs |
| 🛡️ | **Grounding checks** | Every number and citation in an answer is verified against the evidence |
| 📏 | **Measured quality** | 150-question benchmark with a frozen held-out split, bootstrap confidence intervals and fresh blind test sets |
| ⚡ | **Production API** | FastAPI with token auth, rate limiting, caching and privacy-safe logging |
| 🐳 | **One-command stack** | Docker Compose runs the database, API and dashboard together |
| 🤖 | **CI on every push** | 222 automated tests, a secret scanner, and a guard that blocks unexpected network calls |

---

* What was the temperature at the deepest level of float 1902669, cycle 3? (tested; data path)
* What is a float cycle in the Argo sense? (tested as the first half of a mixed question; concept path, from the manuals)

See [Example Questions](#-example-questions) for how each was tested.
## 🏗️ System Architecture

<p align="center">
  <img src="docs/images/architecture.svg" alt="System architecture" width="100%"/>
</p>

---

## 🧭 How a Question Is Answered

```mermaid
flowchart TD
    Q([💬 User question]) --> R{🧭 Router}

    R -->|concept| C[🔎 Hybrid retrieval]
    R -->|data| D[🧮 Rule planner]
    R -->|mixed| S[✂️ Split into clauses]
    R -->|unsupported| X[🚫 Decline with a reason]

    S --> C
    S --> D

    C --> B[BM25] & E[Dense MiniLM]
    B --> F[RRF fusion]
    E --> F
    F --> RR[Cross-encoder rerank → top 5]

    D --> P{Plan valid?}
    P -->|yes| SQL[(🐘 Parameterized SQL)]
    P -->|no| L[🤖 Optional LLM planner]
    L --> G{🛡️ Guard: same float, year,<br/>region, operation, variable?}
    G -->|yes| SQL
    G -->|no| X

    RR --> A[✍️ Answer generator]
    SQL --> A
    A --> K{✅ Grounding checks}
    K -->|pass| OK([📤 Answer + citations + evidence])
    K -->|fail| W([🔍 Evidence shown, answer withheld])

    style Q fill:#e7f6fb,stroke:#2aa7c9
    style OK fill:#eaf8ef,stroke:#2f9e5b
    style X fill:#fdecef,stroke:#d14a68
    style W fill:#fff3e0,stroke:#e8902d
```

---

## 🌊 The Data

| Item | Value |
|---|---|
| 🛰️ Source | Argo Global Data Assembly Centre, Indian Ocean floats |
| 🎈 Floats | **25** |
| 📈 Profiles | **1,956** |
| 📊 Measurement levels | **138,801** |
| 🌡️ Variables | Pressure, temperature, salinity, position, date, cycle |
| ✅ Quality rules | QC flags 1–2 only, adjusted values for A/D data modes, 10 dbar surface rule |
| 📚 Knowledge corpus | Argo User's Manual + QC Manual + profile summaries, **2,826 chunks** |

The ingest pipeline reads the raw **NetCDF** files, applies the Argo quality-control rules, and loads clean tables and views (`v_levels`, `v_profiles`, `v_surface`) into **PostgreSQL 17**. Queries run through a **read-only role**, so the question-answering path can never change the data.

---

## 🔬 Under the Hood

### 🔎 Hybrid Retrieval Engine
- 📄 **Corpus:** the two official Argo manuals plus one summary per profile, chunked by section with a frozen content hash, so results are reproducible.
- 🧠 **Dense search:** `all-MiniLM-L6-v2` embeddings on **ONNX Runtime**, with exact cosine search.
- 🔤 **Keyword search:** a custom **BM25** index.
- 🔀 **Fusion:** **Reciprocal Rank Fusion** (k = 60) over the top 30 of each.
- 🎯 **Reranking:** `ms-marco-MiniLM-L6-v2` cross-encoder rescoring the top 30 down to 5.
- 🔐 Model files are pinned and verified by **SHA-256** before use.

### 🧮 Structured Query Engine
- 🧩 Questions become a typed **Pydantic `QueryPlan`**: operation, variable, filters, region, depth range.
- 📐 Supported operations: **mean, min, max, count, compare, depth profile and anomaly detection** (robust z-score with median/MAD).
- 🧱 SQL is always **parameterized**, never built from raw text.
- 🤖 An **optional LLM planner** helps with unusual wording, but only after the rule planner, and only if a **guard** confirms the plan keeps every float, year, month, region, operation and variable from the question.

### ✍️ Answer Generation & Grounding
- The generator sees **only** the retrieved passages and the SQL result.
- Every sentence must cite a source, either a manual chunk or the SQL result.
- Every number must appear in a cited source.
- If a check fails, the answer is withheld and the evidence is shown instead.

---

## 📏 Evaluation Framework

```mermaid
flowchart LR
    A[📝 150-question benchmark<br/>50 concept · 60 numeric<br/>25 mixed · 15 unanswerable] --> B[🔒 Frozen split<br/>50 dev · 100 held-out<br/>hashed question list]
    B --> C[🏷️ Relevance labels<br/>drafted, cross-checked,<br/>human spot-checked]
    C --> D[⚙️ Retrievers<br/>Dense · BM25 · Hybrid · Reranker]
    D --> E[📊 Metrics<br/>P@5 · Recall@30 · MRR · nDCG@10]
    E --> F[🎲 Bootstrap 95% CIs<br/>paired comparisons]
    F --> G[🆕 Fresh blind sets<br/>written after code freeze]

    style A fill:#e7f6fb,stroke:#2aa7c9
    style G fill:#eaf8ef,stroke:#2f9e5b
```

**Key results**

| Result | Detail |
|---|---|
| 🎯 **Reranker gain** | Improved **MRR@5 by +0.14** and **nDCG@5 by +0.09** over hybrid search, both statistically supported on the held-out set |
| 🔀 **Hybrid vs keyword** | Hybrid search beat BM25 on all four main metrics |
| 🧭 **Concept routing** | **33 / 33** held-out and **12 / 12** fresh concept questions routed correctly |
| 🛡️ **Planner hardening** | Removed every silent wrong number on the 150-question benchmark |
| 🔁 **Reproducible** | Re-runs give identical rankings, with configs, corpus hash, model hashes and library versions saved per run |

Evaluation followed strict hygiene: questions frozen before labelling, held-out questions never used for tuning, and new blind question sets written by an independent process after the code was frozen.

---

## 🚀 Deployment & DevOps

<p align="center">
  <img src="docs/images/deployment.svg" alt="Deployment and CI" width="100%"/>
</p>

| Layer | Details |
|---|---|
| 🔐 **Auth** | Bearer token, constant-time comparison, failed-attempt lockout |
| 🚦 **Rate limiting** | Per-client limits with `Retry-After` headers |
| ⚡ **Caching** | Answer cache keyed by question, corpus hash, model mode and a **database fingerprint**, so it never serves stale data |
| 🕵️ **Privacy** | Logs record a request ID, status and latency, never the question text |
| 🧪 **Testing** | 222 tests, including a guard that fails if any test reaches an external LLM API |
| 🔍 **Secret scanning** | Every push scans tracked files and git history |
| 🧰 **Mock mode** | Runs fully offline by default; live LLM answers are a single switch |

---

## 🛠️ Tech Stack

| Area | Tools |
|---|---|
| 🐍 Language | Python 3.13 |
| 🌊 Data | NetCDF4, xarray, pandas, NumPy |
| 🐘 Database | PostgreSQL 17, pg8000 |
| 🧠 Retrieval | ONNX Runtime, MiniLM embeddings, BM25, cross-encoder reranker |
| ✍️ Generation | Google Gemini (live) with a built-in mock |
| 🧩 Validation | Pydantic |
| ⚡ API | FastAPI, Uvicorn |
| 🖥️ Interface | Streamlit, Plotly |
| 🐳 Ops | Docker Compose, GitHub Actions |

---

## ⚙️ Quick Start

### 1️⃣ Clone and install
```powershell
git clone https://github.com/kanmaniannie180-hub/floatchat_rag.git
cd floatchat_rag
python -m venv --system-site-packages .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r docker/requirements-ci.txt
```

### 2️⃣ Build the knowledge base
```powershell
python scripts/download_reference.py   # Argo manuals
python -m rag3.models fetch all        # pinned ONNX models
python -m rag3.corpus build            # text corpus
python -m rag3.index build             # search index
```

### 3️⃣ Load the database
```powershell
copy .env.example .env                 # set the database passwords
docker compose up -d --wait            # PostgreSQL on 127.0.0.1:5433
python -m db.ingest                    # load the Argo float data
```

### 4️⃣ Run the API and dashboard
```powershell
# Terminal 1: API
$env:FLOATCHAT_API_TOKEN = "your-token"
python -m uvicorn api.app:app --port 8100 --no-proxy-headers

# Terminal 2: dashboard
$env:FLOATCHAT_API_URL = "http://127.0.0.1:8100"
$env:FLOATCHAT_API_TOKEN = "your-token"
python -m streamlit run app.py --server.address 127.0.0.1 --server.port 8501
```

Open **http://localhost:8501** 🎉

> 🔑 For live written answers, add `GEMINI_API_KEY` to `.env` and set `$env:FLOATCHAT_LLM = "live"` before starting the API.

### 🐳 Or run everything in Docker
```powershell
$env:FLOATCHAT_API_TOKEN = "your-token"
docker compose -f docker-compose.stack.yml up -d --build --wait
```

---

## 💬 Try These Questions

| Type | Question |
|---|---|
| 🧮 Data | *What was the temperature at the deepest level of float 1902669, cycle 3?* |
| 🧮 Data | *What is the minimum salinity in float 1900121, cycle 10?* |
| 🧮 Data | *On what date did float 1900121 record its first profile?* |
| 📚 Concept | *What does DATA_MODE = 'A' mean for a real-time file, and which variables must be filled?* |
| 📚 Concept | *What is the Stuck value test and which QC flag results when it fails?* |

---

## 🔌 API Reference

| Endpoint | Auth | Description |
|---|---|---|
| `POST /answer` | 🔐 Bearer token | Ask a question; returns status, answer, citations, evidence and data result |
| `GET /health` | 🌐 Open | Service status and LLM mode |
| `GET /version` | 🔐 Bearer token | Corpus hash, model name and build commit |

```powershell
$body = '{"question": "What was the temperature at the deepest level of float 1902669, cycle 3?"}'
Invoke-RestMethod -Method Post -Uri http://localhost:8100/answer `
  -Headers @{ Authorization = "Bearer $env:FLOATCHAT_API_TOKEN" } `
  -ContentType "application/json" -Body $body
```

---

## 🔭 Tracing

Optional [LangSmith](https://smith.langchain.com) tracing of the answer pipeline. It is **off by default**,
and while off the LangSmith SDK is not even imported, so nothing is sent. It turns on only when both are set:

```powershell
python -m pip install -r docker/requirements-api.txt   # includes the pinned langsmith SDK
$env:FLOATCHAT_TRACING = "langsmith"
$env:LANGSMITH_API_KEY = "<your LangSmith key>"         # environment only; never commit it
$env:LANGSMITH_PROJECT = "floatchat"                    # optional; this is the default
python -m answering "What does QC flag 4 mean?"         # or ask through the API
```

Each question becomes one run, with child spans for routing, retrieval (fusion over BM25 and dense, then
rerank), planning (rule planner, optional LLM planner and its guard), SQL execution, answer generation and
the grounding checks. Route, status, timings, chunk IDs, scores and check results are recorded as metadata.

> ⚠️ **Traces send the question and answer text to LangSmith**, along with the plan, data values and chunk
> IDs. Turn tracing on only where that is acceptable. API keys, tokens and database passwords are replaced
> with `[redacted]` before anything is sent. If LangSmith cannot be reached, answers still work and one
> warning is logged.

---

These two work in the current system (not the first version). Both were answered in the evaluation
([evaluation README](eval/README.md)). With the default mock model the data value and the retrieved
passages are real, and the answer text is a placeholder.

| Question | Path | Tested |
|---|---|---|
| What was the temperature at the deepest level of float 1902669, cycle 3? | data: rule planner, then SQL | Tested: answered with the correct value by the planner and router runs (question `n04`). |
| What is a float cycle in the Argo sense? | concept: search of the manuals | Tested: answered in the live run as the first half of mixed question `n2c06`, not as a question on its own. |
## 📂 Project Structure

```
floatchat_rag/
├── 🧭 answering/      # router, pipeline, answer generator, grounding checks
├── ⚡ api/            # FastAPI service: auth, rate limits, cache, logging
├── 🐘 db/             # schema, NetCDF ingest, views, region definitions
├── 🧮 planner/        # typed query plans, rule planner, LLM planner + guard
├── 🔎 rag3/           # corpus builder, ONNX models, BM25, dense, hybrid, reranker
├── 📏 eval/           # benchmark, labels, metrics, evaluation runners, results
├── 🖥️ views/ app.py   # Streamlit dashboard
├── 🐳 docker/         # images and pinned requirements
├── 🚀 deploy/         # local deployment scripts and notes
├── 🧪 tests/          # 222 automated tests
└── 📖 docs/           # design notes and reference sources
```
---

## 🔌 MCP Server

FloatChat ships with a **Model Context Protocol (MCP) server**, so any MCP-compatible client or agent can query Argo ocean data as a tool.

| Tool | What it does |
|---|---|
| 🌊 `ask_floatchat(question)` | Sends a question to the FloatChat API and returns the status, answer, cited sentences, evidence and data result as structured JSON |
| 💓 `floatchat_health()` | Reports whether the API is up and which LLM mode it is running in |

**✨ Highlights**
- 🔗 Built on the official MCP Python SDK, using the **stdio** transport
- 🔐 Reads the API address and token from the environment; the token is never returned, printed or logged
- 🧾 Declined answers come back as normal results with a reason, while real failures return a clear error code (`no_token`, `api_unavailable`, `api_timeout`, ...)
- 🧪 Tested against a mock API, including a full stdio round trip

**▶️ Try it with the MCP Inspector**
```powershell
python -m pip install -r mcp_server/requirements.txt
$env:FLOATCHAT_API_TOKEN = "your-token"
npx @modelcontextprotocol/inspector -e FLOATCHAT_API_TOKEN=$env:FLOATCHAT_API_TOKEN -e FLOATCHAT_API_URL=http://127.0.0.1:8100 .venv\Scripts\python.exe -m mcp_server.server
```
Then click **Connect → Tools → `ask_floatchat`** and ask a question.

**⚙️ Add it to an MCP client**
```json
{
  "mcpServers": {
    "floatchat": {
      "command": "C:/path/to/floatchat_rag/.venv/Scripts/python.exe",
      "args": ["-m", "mcp_server.server"],
      "env": {
        "FLOATCHAT_API_URL": "http://127.0.0.1:8100",
        "FLOATCHAT_API_TOKEN": "your-token"
      }
    }
  }
}
```

<!-- Add your MCP Inspector screenshot here -->

---

## 🔭 Observability with LangSmith

Every question can be traced end to end in **LangSmith**, showing exactly how the answer was built and how long each step took.

**🌳 What a trace shows**
```
floatchat.answer
├── 🧭 routing
├── 🔎 retrieval
│   ├── 🔀 fusion
│   │   ├── bm25
│   │   └── dense
│   └── 🎯 rerank
├── 🧮 planning → SQL execution        (data questions)
└── ✍️ answer_generation
    ├── 🤖 llm_call
    └── 🛡️ grounding_checks
```

Each step records its route, status, timing, chunk IDs, scores and check results as metadata.

**✨ Highlights**
- 🔕 **Off by default**: the SDK isn't even imported until tracing is switched on
- 🔐 **Secrets redacted**: API keys, tokens and database passwords are replaced with `[redacted]` before anything is sent
- 💪 **Fault-tolerant**: if LangSmith is unreachable, answers still work and one warning is logged

**▶️ Turn it on**
```powershell
$env:FLOATCHAT_TRACING = "langsmith"
$env:LANGSMITH_API_KEY = "your-langsmith-key"
python -m answering --live "What is the Stuck value test and which QC flag results when it fails?"
```
Open LangSmith → **Tracing → floatchat** to see the run.

> ℹ️ Traces include the question and answer text, so enable tracing only where sharing that with LangSmith is acceptable.

<!-- Add your LangSmith trace screenshot here -->

---

## ⚖️ Benchmarked Against LangChain

To check the custom retrieval stack against a standard framework, FloatChat includes a **LangChain baseline**: an `EnsembleRetriever` combining LangChain's `BM25Retriever` with a vector store over the **same frozen corpus and the same MiniLM embeddings**. LangChain's defaults are used, with no tuning on the benchmark.

Both were scored on the same **50 held-out questions**, with frozen labels and paired bootstrap 95% confidence intervals.

| Retriever | P@5 | R@30 | MRR | nDCG@10 | Median latency |
|---|---|---|---|---|---|
| 🔀 FloatChat hybrid | 0.240 | 0.630 | 0.530 | 0.445 | ⚡ **16 ms** |
| 🦜 LangChain ensemble | 0.260 | 0.664 | 0.556 | 0.476 | 100 ms |

**Cut at 5 results**, where the cross-encoder reranker can be compared fairly:

| Retriever | P@5 | MRR@5 | nDCG@5 |
|---|---|---|---|
| 🎯 **FloatChat hybrid + reranker** | **0.288** | **0.651** | **0.487** |
| 🦜 LangChain ensemble | 0.260 | 0.543 | 0.428 |

**📌 Takeaways**
- 🤝 The FloatChat hybrid and LangChain's ensemble are **statistically indistinguishable** in retrieval quality
- ⚡ The FloatChat hybrid is **about 6× faster** per query
- 🏆 FloatChat's cross-encoder reranker **beats the LangChain ensemble on MRR@5** (+0.11, statistically supported)

**▶️ Reproduce it**
```powershell
python -m pip install -r eval/requirements-langchain.txt
python -m eval.run_langchain_baseline             # full comparison, about 2 minutes
python -m eval.run_langchain_baseline --rescore   # rescore saved rankings only
```
Full tables: [`eval/results/langchain_baseline_report.md`](eval/results/langchain_baseline_report.md)

<!-- Add your LangChain comparison screenshots here -->

---

---

## 🗺️ Development Journey

| Phase | Milestone |
|---|---|
| 0️⃣ | 📋 Baseline captured and reproducible starting point tagged |
| 1️⃣ | 🐘 Argo data moved into PostgreSQL with quality-controlled views |
| 2️⃣ | 🧮 Structured query planner with typed plans and safe SQL |
| 3️⃣ | 🔎 Hybrid retrieval and a 150-question benchmark with a frozen held-out split |
| 3️⃣b | 🛡️ Planner hardening: no silent wrong numbers |
| 4️⃣ | ✍️ Router, grounded answer generation, optional LLM planner with guard, live evaluation |
| 5️⃣ | ⚡ FastAPI backend with logging, rate limits and caching; dashboard moved onto the API |
| 6️⃣ | 🐳 Docker, CI, secret scanning, token authentication and local deployment |

---

## 🔭 Future Work

- 🧩 **Richer mixed questions:** answer both the explanation and the number more often in combined questions
- 🌍 **Public deployment** with HTTPS and per-user access keys
- 🧬 **Biogeochemical floats:** oxygen, chlorophyll and nitrate
- 🗺️ **Map and profile plots** rebuilt on top of the API's evidence
- 💬 **Multi-turn conversations** with follow-up questions
- 📈 **Larger evaluation sets** with more human-reviewed labels
- 🌐 **More ocean regions** beyond the Indian Ocean

---

<p align="center">
  <b>🌊 From raw ocean measurements to answers you can trust. 🌊</b>
</p>
