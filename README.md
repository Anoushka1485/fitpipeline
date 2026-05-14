# FitPipeline

An end-to-end data engineering + AI platform for workout tracking and analytics.

## Stack

| Layer | Tool |
|---|---|
| Backend API | FastAPI + Pydantic v2 |
| Operational DB | PostgreSQL + pgvector |
| Analytics Engine | DuckDB + Polars |
| Transforms | dbt (Bronze → Silver → Gold) |
| Orchestration | Dagster |
| AI / RAG | LangChain + Ollama (llama3.2) + sentence-transformers |
| Data Quality | Great Expectations |
| CI/CD | GitHub Actions |

## Data Flow

```
User logs workout
      │
      ▼
PostgreSQL (raw events)         ← Bronze: workout_logs table
      │
      ▼
dbt silver layer                ← Join exercises + users, compute volume
      │
      ▼
dbt gold layer                  ← Weekly KPIs, muscle balance analysis
      │
      ▼
DuckDB (analytics queries)      ← Fast local OLAP
      │
      ▼
Dashboard + AI insights         ← Evidence.dev + Ollama RAG
```

## Setup

### Prerequisites
- Python 3.10+
- Docker Desktop (for PostgreSQL + Ollama)
- [Ollama](https://ollama.com) — pull a model after install: `ollama pull llama3.2`

### Local development

```bash
# 1. Clone and create virtualenv
git clone https://github.com/Anoushka1485/fitpipeline.git
cd fitpipeline
python3.10 -m venv .venv && source .venv/bin/activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Start infrastructure
docker compose up -d

# 4. Copy env and configure
cp .env.example .env

# 5. Run database migrations
alembic upgrade head

# 6. Run dbt transformations
cd dbt && dbt run && dbt test

# 7. Start API
uvicorn app.main:app --reload

# 8. Start Dagster UI
dagster dev -f dagster/definitions.py
```

### API docs
Visit `http://localhost:8000/docs` for the interactive Swagger UI.

### Dagster UI
Visit `http://localhost:3000` for the pipeline orchestration dashboard.

## Project Structure

```
fitpipeline/
├── app/              # FastAPI backend
│   ├── routes/       # Workout, user, exercise endpoints
│   ├── models.py     # SQLAlchemy ORM models
│   └── schemas.py    # Pydantic request/response schemas
├── ai/               # LangChain + Ollama RAG pipeline
├── dbt/              # Bronze → Silver → Gold transformations
│   └── models/
│       ├── bronze/   # Raw source views
│       ├── silver/   # Cleaned + enriched tables
│       └── gold/     # Aggregated KPI tables
├── dagster/          # Orchestration assets and jobs
├── dashboard/        # Evidence.dev analytics dashboards
├── scripts/          # Seed data and utility scripts
└── .github/          # CI/CD workflows
```
