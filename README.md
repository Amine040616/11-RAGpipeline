# Production RAG Platform

Enterprise-grade Retrieval-Augmented Generation (RAG) platform built with:

- FastAPI
- Groq
- Llama 3.3 70B Versatile
- BGE-M3 Embeddings
- FAISS
- BM25 Hybrid Retrieval
- Cross Encoder Reranking
- SQLite Metadata Store
- Evaluation Framework
- Monitoring Dashboard

---

# Features

## Ingestion

Supported sources:

- PDF
- DOCX
- TXT
- Markdown
- URLs

Capabilities:

- Metadata extraction
- SHA256 fingerprinting
- Duplicate detection
- Document versioning
- Adaptive chunking

---

## Retrieval

Hybrid Retrieval:

- BM25
- FAISS Vector Search
- Reciprocal Rank Fusion (RRF)

Reranking:

- cross-encoder/ms-marco-MiniLM-L-6-v2

---

## Generation

Provider:

- Groq

Model:

- llama-3.3-70b-versatile

Capabilities:

- Citation-aware responses
- Confidence scoring
- Source attribution

---

## Monitoring

Dashboard includes:

- Documents indexed
- Chunks indexed
- Query count
- Average latency
- Retrieval metrics
- Top searched questions

---

## Evaluation Framework

Retrieval Metrics:

- Recall@K
- Precision@K
- MRR
- Hit Rate

Generation Metrics:

- Faithfulness
- Citation Coverage
- Context Utilization

System Metrics:

- Latency
- Token Usage
- Estimated Cost

---

# Architecture

```text
rag-platform/
│
├── api/
├── config/
├── core/
├── providers/
├── ingestion/
├── indexing/
├── retrieval/
├── reranking/
├── generation/
├── monitoring/
├── evaluation/
├── frontend/
├── repositories/
├── database_models/
├── tests/
│
└── app.py
```

# Installation

## Create Virtual Environment

```bash
python -m venv .venv
```

Windows:

```bash
.venv\Scripts\activate
```

Linux/Mac:

```bash
source .venv/bin/activate
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

## Configure Environment

```bash
copy .env.example .env
```

Fill:

```env
GROQ_API_KEY=your_key_here
```

# Run Application

```bash
uvicorn app:app --reload
```

Application:

```text
http://localhost:8000
```

Swagger:

```text
http://localhost:8000/docs
```

Redoc:

```text
http://localhost:8000/redoc
```

# API Endpoints

## Health

```http
GET /api/v1/health
```

## Upload Files

```http
POST /api/v1/ingest
```

## Upload URLs

```http
POST /api/v1/ingest/urls
```

## Query

```http
POST /api/v1/query
```

## Dashboard

```http
GET /api/v1/dashboard
```

## Evaluation

```http
POST /api/v1/evaluation
```

# Project Goals

This project demonstrates:

- Production-grade RAG architecture
- Provider Factory Pattern
- Dependency Injection
- Hybrid Retrieval
- Cross Encoder Reranking
- Monitoring
- Evaluation
- Testability
- Maintainability

# License

Educational Project
