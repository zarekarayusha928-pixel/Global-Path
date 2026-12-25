# GlobalPath — Backend API (`FastAPI` + `SQLAlchemy` + `PostgreSQL`)

Modular-monolith backend following [backend_architecture.md](../docs/architecture/backend_architecture.md).

## Prerequisites
- **Python 3.11+** (tested locally on Python 3.13)
- **PostgreSQL 16** *(with `pgvector` extension enabled when Phase 16 RAG begins)* — optional Docker Compose file provided at repo root (`docker-compose.yml`).

## Setup (Windows PowerShell)

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
Copy-Item .env.example .env
# Edit .env with your local PostgreSQL URL (never commit .env!)
```

## Optional Local PostgreSQL (Docker)

From the repository root:

```powershell
docker compose up -d
```

## Database Migrations (Alembic)

```powershell
cd backend
alembic current          # Verify DB connection & current revision
alembic upgrade head     # Apply migrations
# Generate a new migration after adding SQLAlchemy models:
# alembic revision --autogenerate -m "describe_change"
```

## Run Development Server

```powershell
cd backend
uvicorn app.main:app --reload --port 8000
```

- Liveness check: `http://localhost:8000/health` and `http://localhost:8000/api/v1/health`
- DB readiness check: `http://localhost:8000/ready` and `http://localhost:8000/api/v1/ready` *(returns `503` honestly when PostgreSQL is not reachable)*
- Interactive OpenAPI docs (non-production only): `http://localhost:8000/docs`

## Lint, Format & Tests

```powershell
cd backend
ruff check .
ruff format --check .
pytest
```

## Environment Rules
- Never commit `.env` or secrets.
- Always keep `.env.example` updated with placeholder values only.
- Structured JSON logs automatically redact sensitive keys (`password`, `token`, `authorization`, `api_key`, `otp`, etc.).
