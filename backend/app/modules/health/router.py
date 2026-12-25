"""Liveness and database readiness endpoints (no secrets or internal details exposed)."""

from datetime import UTC, datetime

from fastapi import APIRouter
from fastapi.responses import JSONResponse
from pydantic import BaseModel

from app.core.config import get_settings
from app.core.database import check_database_connection

router = APIRouter(tags=["Health"])


class HealthResponse(BaseModel):
    status: str
    service: str
    environment: str
    timestamp: str


class ReadyResponse(BaseModel):
    status: str
    database: str
    timestamp: str


@router.get("/health", response_model=HealthResponse, summary="API liveness check")
def health_check() -> HealthResponse:
    settings = get_settings()
    return HealthResponse(
        status="ok",
        service=settings.app_name,
        environment=settings.app_env,
        timestamp=datetime.now(UTC).isoformat(),
    )


@router.get("/ready", response_model=ReadyResponse, summary="API & PostgreSQL readiness check")
def readiness_check() -> JSONResponse | ReadyResponse:
    db_ok, db_status = check_database_connection()
    payload = ReadyResponse(
        status="ready" if db_ok else "degraded",
        database=db_status,
        timestamp=datetime.now(UTC).isoformat(),
    )
    if not db_ok:
        return JSONResponse(status_code=503, content=payload.model_dump())
    return payload
