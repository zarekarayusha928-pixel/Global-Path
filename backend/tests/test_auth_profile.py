"""Security, auth, RBAC, rate-limit, password-handling, and profile isolation tests."""

from __future__ import annotations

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
from app.core.email import email_provider
from app.core.rate_limit import rate_limiter
from app.core.security import hash_password, verify_password
from app.db.seed import seed_reference_data
from app.main import create_app
from app.modules.auth.models import Role, User, UserRole

BACKEND_DIR = Path(__file__).resolve().parents[1]


@pytest.fixture()
def auth_env(tmp_path: Path, monkeypatch):
    monkeypatch.setenv("APP_ENV", "test")
    get_settings.cache_clear()
    email_provider.clear()
    rate_limiter.reset()

    db_path = tmp_path / "auth_test.db"
    db_url = f"sqlite:///{db_path}"

    alembic_cfg = Config(str(BACKEND_DIR / "alembic.ini"))
    alembic_cfg.set_main_option("script_location", str(BACKEND_DIR / "alembic"))
    alembic_cfg.set_main_option("sqlalchemy.url", db_url)
    command.upgrade(alembic_cfg, "head")

    engine = create_engine(
        db_url,
        connect_args={"check_same_thread": False},
        future=True,
    )

    @event.listens_for(engine, "connect")
    def _fk_on(dbapi_conn, _conn_record) -> None:
        cur = dbapi_conn.cursor()
        cur.execute("PRAGMA foreign_keys=ON")
        cur.close()

    session_factory = sessionmaker(
        bind=engine, autoflush=False, autocommit=False, expire_on_commit=False
    )

    with session_factory() as seed_session:
        seed_reference_data(seed_session)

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
        email_provider.clear()
        rate_limiter.reset()


def test_password_hashing_uses_salted_scrypt() -> None:
    h1 = hash_password("StrongPass123")
    h2 = hash_password("StrongPass123")
    assert h1.startswith("scrypt$")
    assert h1 != h2  # unique random salt per hash
    assert "StrongPass123" not in h1
    assert verify_password("StrongPass123", h1) is True
    assert verify_password("WrongPass123", h1) is False
    assert verify_password("StrongPass123", "not-a-valid-hash") is False


def test_register_login_verify_csrf_and_logout_flow(auth_env) -> None:
    app, session_factory = auth_env
    client = TestClient(app)

    # Weak password & missing age confirmation rejected
    bad_age = client.post(
        "/api/v1/auth/register",
        json={
            "email": "young@example.test",
            "password": "StrongPassword1",
            "full_name": "Young Learner",
            "age_confirmed_18_plus": False,
        },
    )
    assert bad_age.status_code == 422

    weak_pw = client.post(
        "/api/v1/auth/register",
        json={
            "email": "weak@example.test",
            "password": "short",
            "full_name": "Weak Pw",
            "age_confirmed_18_plus": True,
        },
    )
    assert weak_pw.status_code == 422

    # Valid registration
    reg = client.post(
        "/api/v1/auth/register",
        json={
            "email": "  Aarav@Example.Test ",
            "password": "SafePassword2026",
            "full_name": "Aarav Sharma",
            "age_confirmed_18_plus": True,
        },
    )
    assert reg.status_code == 201
    body = reg.json()
    assert body["user"]["email"] == "aarav@example.test"
    assert "password" not in body["user"]
    assert "password_hash" not in body["user"]
    assert "token_hash" not in body
    assert body["user"]["is_email_verified"] is False
    assert body["user"]["roles"] == ["student"]
    assert "gp_session=" in reg.headers.get("set-cookie", "")
    assert "httponly" in reg.headers.get("set-cookie", "").lower()
    csrf = body["csrf_token"]

    # Password stored hashed in DB
    with session_factory() as db:
        u = db.scalar(select(User).where(User.email == "aarav@example.test"))
        assert u is not None
        assert u.password_hash.startswith("scrypt$")
        assert u.password_hash != "SafePassword2026"

    # Duplicate email rejected cleanly
    dup = client.post(
        "/api/v1/auth/register",
        json={
            "email": "aarav@example.test",
            "password": "AnotherPassword2026",
            "full_name": "Duplicate",
            "age_confirmed_18_plus": True,
        },
    )
    assert dup.status_code == 409

    # Single-use email verification token
    verify_msg = next(m for m in email_provider.outbox if m.purpose == "email_verification")
    verify_res = client.post(
        "/api/v1/auth/verify-email",
        json={"token": verify_msg.raw_token_for_dev_tests},
    )
    assert verify_res.status_code == 200
    reused = client.post(
        "/api/v1/auth/verify-email",
        json={"token": verify_msg.raw_token_for_dev_tests},
    )
    assert reused.status_code == 400

    # Logout without CSRF fails (403); with CSRF succeeds (200)
    assert client.post("/api/v1/auth/logout").status_code == 403
    assert client.post("/api/v1/auth/logout", headers={"X-CSRF-Token": "wrong"}).status_code == 403
    assert client.post("/api/v1/auth/logout", headers={"X-CSRF-Token": csrf}).status_code == 200
    assert client.get("/api/v1/auth/me").status_code == 401


def test_forgot_reset_password_and_rate_limiting(auth_env) -> None:
    app, _ = auth_env
    client = TestClient(app)

    client.post(
        "/api/v1/auth/register",
        json={
            "email": "priya@example.test",
            "password": "InitialPassword1",
            "full_name": "Priya Patel",
            "age_confirmed_18_plus": True,
        },
    )

    # Non-enumerating forgot-password responses must match identically
    r_missing = client.post("/api/v1/auth/forgot-password", json={"email": "nobody@example.test"})
    r_exists = client.post("/api/v1/auth/forgot-password", json={"email": "priya@example.test"})
    assert r_missing.status_code == 200
    assert r_exists.status_code == 200
    assert r_missing.json() == r_exists.json()

    reset_msg = next(m for m in email_provider.outbox if m.purpose == "password_reset")
    reset_ok = client.post(
        "/api/v1/auth/reset-password",
        json={"token": reset_msg.raw_token_for_dev_tests, "new_password": "UpdatedPassword2"},
    )
    assert reset_ok.status_code == 200

    # Existing session revoked after reset
    assert client.get("/api/v1/auth/me").status_code == 401
    # Reusing reset token fails
    assert (
        client.post(
            "/api/v1/auth/reset-password",
            json={"token": reset_msg.raw_token_for_dev_tests, "new_password": "ThirdPassword3"},
        ).status_code
        == 400
    )

    # Old password fails; new password works
    bad_login = client.post(
        "/api/v1/auth/login",
        json={"email": "priya@example.test", "password": "InitialPassword1"},
    )
    unknown_login = client.post(
        "/api/v1/auth/login",
        json={"email": "unknown@example.test", "password": "InitialPassword1"},
    )
    assert bad_login.status_code == 401
    assert unknown_login.status_code == 401
    assert bad_login.json()["error"]["message"] == unknown_login.json()["error"]["message"]

    good_login = client.post(
        "/api/v1/auth/login",
        json={"email": "priya@example.test", "password": "UpdatedPassword2"},
    )
    assert good_login.status_code == 200

    # Rate limit trips at 11th login attempt for same IP + email within window
    statuses = [
        client.post(
            "/api/v1/auth/login",
            json={"email": "ratelimit@example.test", "password": "wrong"},
        ).status_code
        for _ in range(11)
    ]
    assert 429 in statuses


def test_rbac_blocks_student_and_allows_admin(auth_env) -> None:
    app, session_factory = auth_env
    client = TestClient(app)

    assert client.get("/api/v1/auth/admin-check").status_code == 401

    client.post(
        "/api/v1/auth/register",
        json={
            "email": "member@example.test",
            "password": "MemberPassword1",
            "full_name": "Member User",
            "age_confirmed_18_plus": True,
        },
    )
    assert client.get("/api/v1/auth/admin-check").status_code == 403

    with session_factory() as db:
        user = db.scalar(select(User).where(User.email == "member@example.test"))
        admin_role = db.scalar(select(Role).where(Role.code == "admin"))
        assert user is not None and admin_role is not None
        db.add(UserRole(user_id=user.id, role_id=admin_role.id))
        db.commit()

    assert client.get("/api/v1/auth/admin-check").status_code == 200


def test_profile_crud_privacy_and_cross_user_isolation(auth_env) -> None:
    app, _ = auth_env
    alice = TestClient(app)
    bob = TestClient(app)

    # Unauthenticated profile access blocked
    assert alice.get("/api/v1/profile").status_code == 401

    reg_a = alice.post(
        "/api/v1/auth/register",
        json={
            "email": "alice.profile@example.test",
            "password": "AlicePassword1",
            "full_name": "Alice",
            "age_confirmed_18_plus": True,
        },
    )
    csrf_a = reg_a.json()["csrf_token"]

    reg_b = bob.post(
        "/api/v1/auth/register",
        json={
            "email": "bob.profile@example.test",
            "password": "BobPassword1",
            "full_name": "Bob",
            "age_confirmed_18_plus": True,
        },
    )
    csrf_b = reg_b.json()["csrf_token"]

    # Default privacy is strictly private
    initial_p = alice.get("/api/v1/profile").json()
    assert initial_p["privacy_settings"]["share_academics_by_default"] is False
    assert initial_p["privacy_settings"]["share_budget_by_default"] is False
    assert initial_p["privacy_settings"]["share_documents_by_default"] is False

    # Invalid budget range (max < min) rejected
    bad_budget = alice.put(
        "/api/v1/profile",
        headers={"X-CSRF-Token": csrf_a},
        json={
            "preferred_currency": "INR",
            "approx_budget_amount": 3000000,
            "approx_budget_max_amount": 1000000,
            "english_exam_status": "preparing",
            "application_progress_stage": "shortlisting",
            "preferred_country_codes": ["DE"],
        },
    )
    assert bad_budget.status_code == 422

    # Valid profile update
    updated = alice.put(
        "/api/v1/profile",
        headers={"X-CSRF-Token": csrf_a},
        json={
            "display_name": "Alice K",
            "phone_number": "+91-9000000000",
            "current_education_level": "undergraduate_graduate",
            "preferred_currency": "INR",
            "intended_degree_level": "masters",
            "intended_subject": "Data Science",
            "target_intake_term": "winter",
            "target_intake_year": 2027,
            "approx_budget_amount": 1500000,
            "approx_budget_max_amount": 2500000,
            "approx_budget_currency": "INR",
            "english_exam_status": "booked",
            "application_progress_stage": "preparing_documents",
            "preferred_country_codes": ["DE", "IE"],
            "complete_onboarding": True,
        },
    )
    assert updated.status_code == 200
    assert updated.json()["preferred_country_codes"] == ["DE", "IE"]
    assert updated.json()["onboarding_completed_at"] is not None

    # Alice adds academic record
    acad = alice.post(
        "/api/v1/profile/academics",
        headers={"X-CSRF-Token": csrf_a},
        json={
            "record_type": "undergraduate",
            "degree_name": "B.Tech CSE",
            "score_value": 8.4,
            "score_max": 10,
            "grading_scale": "CGPA / 10",
            "completion_year": 2025,
        },
    )
    assert acad.status_code == 201
    acad_id = acad.json()["id"]

    # Cross-user security check: Bob sees none of Alice's data and cannot mutate/delete her record
    bob_profile = bob.get("/api/v1/profile").json()
    assert bob_profile["academic_records"] == []
    assert bob_profile["display_name"] == "Bob"
    assert bob_profile["phone_number"] is None

    assert (
        bob.patch(
            f"/api/v1/profile/academics/{acad_id}",
            headers={"X-CSRF-Token": csrf_b},
            json={"degree_name": "Hacked"},
        ).status_code
        == 404
    )
    assert (
        bob.delete(
            f"/api/v1/profile/academics/{acad_id}",
            headers={"X-CSRF-Token": csrf_b},
        ).status_code
        == 404
    )

    # Alice's record remains intact
    alice_after = alice.get("/api/v1/profile").json()
    assert len(alice_after["academic_records"]) == 1
    assert alice_after["academic_records"][0]["degree_name"] == "B.Tech CSE"
