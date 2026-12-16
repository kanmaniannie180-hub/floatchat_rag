# FloatChat-RAG 🌊

## Retrieval-Augmented Ocean Intelligence Assistant

FloatChat-RAG is an AI-powered ocean intelligence platform that transforms ARGO oceanographic measurements into explainable scientific insights using Retrieval-Augmented Generation (RAG), semantic search, and large language models.

Developed for the Neural Nexus AI/ML Hackathon 2026.

---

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

* Which profiles indicate deep ocean conditions?
* Find profiles with high salinity levels.
* Which profiles show the warmest temperatures?
* Compare deep and surface ocean conditions.

and receive evidence-backed scientific explanations.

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
│   ├── create_documents.py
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

Install dependencies:

```bash
pip install -r requirements.txt
```

The assistant page talks only to the HTTP API (below), so start that first. Set `FLOATCHAT_API_URL` if it
is not at `http://127.0.0.1:8000`.

Launch:

```bash
python -m streamlit run app.py
```


### HTTP API

```bash
pip install -r api/requirements.txt
docker compose up -d --wait
python -m uvicorn api.app:app
```

`POST /answer`, `GET /health` and `GET /version` on 127.0.0.1:8000. The language model is a mock unless
`FLOATCHAT_LLM=live` is set in the process environment and `GEMINI_API_KEY` is available. There is no
authentication, so do not expose it beyond the local machine.

`POST /answer` allows 10 requests per 60 s per client (`FLOATCHAT_RATE_LIMIT`, `FLOATCHAT_RATE_WINDOW`).
Answered and partial results are cached in memory for 3600 s, up to 256 entries (`FLOATCHAT_CACHE_TTL`,
0 switches it off; `FLOATCHAT_CACHE_SIZE`). The cache key includes a fingerprint of the database (row counts,
ingest time, row versions, view definitions), so a cached answer is not returned after the data changes;
this replaces the earlier need to restart after re-ingesting. Request logs hold
the question's length and a hash, never its text.

---

## 📈 Example RAG Workflow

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
