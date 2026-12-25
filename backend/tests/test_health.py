"""Baseline unit tests for GlobalPath API initialization."""

from fastapi.testclient import TestClient

from app.core.logging import redact_mapping
from app.main import app

client = TestClient(app)


def test_health_check_root_returns_ok() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "ok"
    assert "GlobalPath" in body["service"]
    assert "X-Request-ID" in response.headers
    assert response.headers["X-Content-Type-Options"] == "nosniff"


def test_health_check_v1_returns_ok() -> None:
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_ready_endpoint_handles_db_check_safely(monkeypatch) -> None:
    monkeypatch.setattr(
        "app.modules.health.router.check_database_connection",
        lambda: (True, "connected"),
    )
    ok_res = client.get("/api/v1/ready")
    assert ok_res.status_code == 200
    assert ok_res.json()["database"] == "connected"

    monkeypatch.setattr(
        "app.modules.health.router.check_database_connection",
        lambda: (False, "unavailable"),
    )
    fail_res = client.get("/api/v1/ready")
    assert fail_res.status_code == 503
    assert fail_res.json()["database"] == "unavailable"


def test_cors_allows_configured_local_origin() -> None:
    response = client.options(
        "/api/v1/health",
        headers={
            "Origin": "http://localhost:5173",
            "Access-Control-Request-Method": "GET",
        },
    )
    assert response.status_code == 200
    assert response.headers["access-control-allow-origin"] == "http://localhost:5173"


def test_log_redaction_strips_sensitive_keys() -> None:
    cleaned = redact_mapping(
        {
            "request_id": "req_123",
            "password": "super-secret-password",
            "authorization": "Bearer abc",
            "api_key": "sk-test",
            "otp": "999999",
        }
    )
    assert cleaned["request_id"] == "req_123"
    assert cleaned["password"] == "[REDACTED]"
    assert cleaned["authorization"] == "[REDACTED]"
    assert cleaned["api_key"] == "[REDACTED]"
    assert cleaned["otp"] == "[REDACTED]"
