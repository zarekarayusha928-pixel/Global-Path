"""Integration tests for student dashboard summary API and public feedback persistence."""

from __future__ import annotations

import uuid
from datetime import date, timedelta
from decimal import Decimal
from pathlib import Path

import pytest
from alembic.config import Config
from fastapi.testclient import TestClient
from sqlalchemy import create_engine, event, select
from sqlalchemy.orm import sessionmaker

import app.db.models  # noqa: F401
from alembic import command
from app.core.config import get_settings
from app.core.database import get_db
from app.core.rate_limit import rate_limiter
from app.db.seed import seed_reference_data
from app.main import create_app
from app.modules.applications.models import Application, Task
from app.modules.auth.models import User
from app.modules.catalog.models import SavedItem, University
from app.modules.dashboard.models import FeedbackMessage
from app.modules.finance.models import FinancialPlan

BACKEND_DIR = Path(__file__).resolve().parents[1]


@pytest.fixture()
def app_env(tmp_path: Path, monkeypatch):
    monkeypatch.setenv("APP_ENV", "test")
    get_settings.cache_clear()
    rate_limiter.reset()

    db_path = tmp_path / "dashboard_test.db"
    db_url = f"sqlite:///{db_path}"

    alembic_cfg = Config(str(BACKEND_DIR / "alembic.ini"))
    alembic_cfg.set_main_option("script_location", str(BACKEND_DIR / "alembic"))
    alembic_cfg.set_main_option("sqlalchemy.url", db_url)
    command.upgrade(alembic_cfg, "head")

    engine = create_engine(db_url, connect_args={"check_same_thread": False}, future=True)

    @event.listens_for(engine, "connect")
    def _fk_on(dbapi_conn, _conn_record) -> None:
        cur = dbapi_conn.cursor()
        cur.execute("PRAGMA foreign_keys=ON")
        cur.close()

    session_factory = sessionmaker(
        bind=engine, autoflush=False, autocommit=False, expire_on_commit=False
    )
    with session_factory() as seed_db:
        seed_reference_data(seed_db)

    app = create_app()

    def override_get_db():
        with session_factory() as db:
            yield db

    app.dependency_overrides[get_db] = override_get_db
    try:
        yield app, session_factory
    finally:
        app.dependency_overrides.clear()
        engine.dispose()
        get_settings.cache_clear()
        rate_limiter.reset()


def test_dashboard_requires_auth_and_shows_honest_empty_state(app_env) -> None:
    app, _ = app_env
    client = TestClient(app)

    assert client.get("/api/v1/dashboard/summary").status_code == 401

    reg = client.post(
        "/api/v1/auth/register",
        json={
            "email": "new.student@example.test",
            "password": "StrongPassword1",
            "full_name": "Rohan",
            "age_confirmed_18_plus": True,
        },
    )
    assert reg.status_code == 201

    summary = client.get("/api/v1/dashboard/summary")
    assert summary.status_code == 200
    data = summary.json()
    assert data["user_name"] == "Rohan"
    assert data["saved_universities_count"] == 0
    assert data["saved_scholarships_count"] == 0
    assert data["pending_documents_count"] == 0
    assert data["upcoming_deadlines"] == []
    assert data["application_progress"]["total_applications"] == 0
    assert data["financial_summary"]["plan_count"] == 0
    # Only 1 of 10 fields completed initially (display_name)
    assert data["profile_completion"]["completed_fields"] == 1
    assert data["profile_completion"]["percentage"] == 10


def test_dashboard_aggregates_real_rows_and_isolates_users(app_env) -> None:
    app, session_factory = app_env
    alice = TestClient(app)
    bob = TestClient(app)

    alice.post(
        "/api/v1/auth/register",
        json={
            "email": "alice.dash@example.test",
            "password": "AlicePassword1",
            "full_name": "Alice",
            "age_confirmed_18_plus": True,
        },
    )
    bob.post(
        "/api/v1/auth/register",
        json={
            "email": "bob.dash@example.test",
            "password": "BobPassword1",
            "full_name": "Bob",
            "age_confirmed_18_plus": True,
        },
    )

    with session_factory() as db:
        alice_user = db.scalar(select(User).where(User.email == "alice.dash@example.test"))
        assert alice_user is not None

        uni = University(
            slug="fixture-uni-dash",
            name="Test Fixture University",
            country_code="DE",
            verification_status="draft",
        )
        db.add(uni)
        db.flush()

        db.add(SavedItem(user_id=alice_user.id, entity_type="university", entity_id=uni.id))
        db.add(SavedItem(user_id=alice_user.id, entity_type="scholarship", entity_id=uuid.uuid4()))

        app_rec = Application(
            user_id=alice_user.id,
            university_id=uni.id,
            user_status="in_progress",
            application_deadline_date=date.today() + timedelta(days=30),
        )
        db.add(app_rec)
        db.flush()
        db.add(
            Task(
                user_id=alice_user.id,
                application_id=app_rec.id,
                category="sop",
                title="Draft SOP v1",
                status="todo",
                due_date=date.today() + timedelta(days=10),
            )
        )
        db.add(
            FinancialPlan(
                user_id=alice_user.id,
                name="Germany Plan",
                country_code="DE",
                plan_currency="INR",
                available_savings_amount=Decimal("400000.00"),
            )
        )
        db.commit()

    alice_data = alice.get("/api/v1/dashboard/summary").json()
    assert alice_data["saved_universities_count"] == 1
    assert alice_data["saved_scholarships_count"] == 1
    assert alice_data["pending_documents_count"] == 1
    assert alice_data["application_progress"]["in_progress_count"] == 1
    assert alice_data["financial_summary"]["plan_count"] == 1
    assert alice_data["financial_summary"]["latest_plan_name"] == "Germany Plan"
    assert len(alice_data["upcoming_deadlines"]) == 2
    assert alice_data["upcoming_deadlines"][0]["title"] == "Draft SOP v1"

    # Bob sees strictly zero of Alice's rows
    bob_data = bob.get("/api/v1/dashboard/summary").json()
    assert bob_data["saved_universities_count"] == 0
    assert bob_data["saved_scholarships_count"] == 0
    assert bob_data["pending_documents_count"] == 0
    assert bob_data["application_progress"]["total_applications"] == 0
    assert bob_data["financial_summary"]["plan_count"] == 0
    assert bob_data["upcoming_deadlines"] == []


def test_feedback_persistence_validation_and_rate_limit(app_env) -> None:
    app, session_factory = app_env
    client = TestClient(app)

    bad = client.post(
        "/api/v1/feedback",
        json={"name": "Test", "email": "not-an-email", "category": "general", "message": "short"},
    )
    assert bad.status_code == 422

    ok = client.post(
        "/api/v1/feedback",
        json={
            "name": "Priya",
            "email": "priya@example.test",
            "category": "data_correction",
            "message": "Found a broken link on a portal reference page.",
        },
    )
    assert ok.status_code == 201
    assert ok.json()["status"] == "new"

    with session_factory() as db:
        rows = db.scalars(select(FeedbackMessage)).all()
        assert len(rows) == 1
        assert rows[0].category == "data_correction"

    # Rate limit triggers at 6th submission within window
    codes = [
        client.post(
            "/api/v1/feedback",
            json={
                "name": "Spam",
                "email": "spam@example.test",
                "category": "general",
                "message": "Repeated feedback message body text.",
            },
        ).status_code
        for _ in range(5)
    ]
    assert 429 in codes
