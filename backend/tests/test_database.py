"""Database schema, migration, constraint, cascade, seed, and isolation tests.

NOTE:
- These tests exercise the real Alembic migration (`upgrade head` -> `downgrade base` ->
  `upgrade head`) and ORM constraints against a clean SQLite database with
  `PRAGMA foreign_keys=ON` because PostgreSQL/Docker is not installed on this workstation.
- PostgreSQL-dialect compilation (native UUID, JSONB, NUMERIC, TIMESTAMPTZ, FK/CHECK DDL)
  is also verified explicitly using SQLAlchemy's `postgresql.dialect()` and Alembic offline SQL.
"""

from __future__ import annotations

import uuid
from datetime import UTC, date, datetime
from decimal import Decimal
from pathlib import Path

import pytest
from alembic.config import Config
from sqlalchemy import create_engine, event, inspect, select, text
from sqlalchemy.dialects import postgresql
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session, sessionmaker
from sqlalchemy.schema import CreateTable

import app.db.models  # noqa: F401
from alembic import command
from app.core.database import Base
from app.db.seed import seed_reference_data
from app.modules.applications.models import Application, Task
from app.modules.auth.models import Role, User, UserRole
from app.modules.catalog.models import (
    Country,
    Course,
    Exam,
    ExamRequirement,
    SavedItem,
    University,
)
from app.modules.community.models import (
    Conversation,
    MentorProfile,
    MentorshipRequest,
    Message,
    UserBlock,
)
from app.modules.documents.models import ApplicationDocument, Document
from app.modules.finance.models import FinancialPlan, FinancialPlanItem, FxRate
from app.modules.notifications.models import Notification
from app.modules.profile.models import AcademicRecord, StudentProfile
from app.modules.provenance.models import AdminAuditLog, DataSource

BACKEND_DIR = Path(__file__).resolve().parents[1]


@pytest.fixture()
def migrated_sqlite_engine(tmp_path: Path):
    """Create a brand-new SQLite file DB, run Alembic upgrade/downgrade/upgrade, enforce FKs."""
    db_path = tmp_path / "test_clean.db"
    db_url = f"sqlite:///{db_path}"

    alembic_cfg = Config(str(BACKEND_DIR / "alembic.ini"))
    alembic_cfg.set_main_option("script_location", str(BACKEND_DIR / "alembic"))
    alembic_cfg.set_main_option("sqlalchemy.url", db_url)

    # Full clean round-trip: upgrade -> downgrade -> upgrade
    command.upgrade(alembic_cfg, "head")
    command.downgrade(alembic_cfg, "base")
    command.upgrade(alembic_cfg, "head")

    engine = create_engine(db_url, future=True)

    @event.listens_for(engine, "connect")
    def _enable_sqlite_fks(dbapi_connection, _connection_record) -> None:
        cursor = dbapi_connection.cursor()
        cursor.execute("PRAGMA foreign_keys=ON")
        cursor.close()

    try:
        yield engine
    finally:
        engine.dispose()


@pytest.fixture()
def db_session(migrated_sqlite_engine):
    factory = sessionmaker(bind=migrated_sqlite_engine, expire_on_commit=False)
    with factory() as session:
        yield session


def _make_user(session: Session, email: str) -> User:
    user = User(
        email=email,
        password_hash="argon2id$test-placeholder-hash",
        is_email_verified=True,
        age_confirmed_18_plus=True,
        account_status="active",
    )
    session.add(user)
    session.flush()
    return user


def test_migration_matches_orm_tables(migrated_sqlite_engine) -> None:
    inspector = inspect(migrated_sqlite_engine)
    db_tables = set(inspector.get_table_names()) - {"alembic_version"}
    orm_tables = set(Base.metadata.tables.keys())
    assert db_tables == orm_tables
    assert len(orm_tables) == 42


def test_postgresql_ddl_compiles_native_types() -> None:
    pg = postgresql.dialect()
    compiled = {
        t.name: str(CreateTable(t).compile(dialect=pg)) for t in Base.metadata.sorted_tables
    }

    assert "UUID" in compiled["users"]
    assert "JSONB" in compiled["student_profiles"]
    assert "JSONB" in compiled["scholarship_eligibility_rules"]
    assert "NUMERIC(14, 2)" in compiled["financial_plan_items"]
    assert "NUMERIC(18, 8)" in compiled["fx_rates"]
    assert "TIMESTAMP WITH TIME ZONE" in compiled["admin_audit_logs"]
    assert "ck_data_sources_verified_requires_review" in compiled["data_sources"]
    assert "ck_exam_requirements_exactly_one_target_matches_scope" in compiled["exam_requirements"]


def test_seed_data_is_idempotent_and_honest(db_session: Session) -> None:
    first = seed_reference_data(db_session)
    assert first["roles"] == 5
    assert first["permissions"] == 7
    assert first["countries"] == 7
    assert first["exams"] == 7
    assert first["sources"] >= 9

    second = seed_reference_data(db_session)
    assert second == {"roles": 0, "permissions": 0, "countries": 0, "sources": 0, "exams": 0}

    # Verify zero fabricated universities, courses, scholarships, or unreviewed verified claims.
    assert db_session.scalar(select(University)) is None
    assert db_session.scalar(select(Course)) is None
    sources = db_session.scalars(select(DataSource)).all()
    assert all(s.verification_status == "needs_review" for s in sources)
    assert all(s.reviewed_by_id is None for s in sources)
    exams = db_session.scalars(select(Exam)).all()
    assert all(e.official_fee_amount is None for e in exams)


def test_verified_data_source_requires_reviewer_and_timestamp(db_session: Session) -> None:
    bad = DataSource(
        url="https://example.gov/bad",
        title="Unreviewed Claim",
        publisher_name="Test",
        source_type="government_immigration",
        reliability_classification="official_source",
        verification_status="verified",
        reviewed_by_id=None,
        last_checked_at=None,
    )
    db_session.add(bad)
    with pytest.raises(IntegrityError):
        db_session.commit()
    db_session.rollback()

    reviewer = _make_user(db_session, "reviewer@example.test")
    good = DataSource(
        url="https://example.gov/good",
        title="Reviewed Source",
        publisher_name="Test Authority",
        source_type="government_immigration",
        reliability_classification="official_source",
        verification_status="verified",
        reviewed_by_id=reviewer.id,
        last_checked_at=datetime.now(UTC),
    )
    db_session.add(good)
    db_session.commit()
    assert good.id is not None


def test_exam_requirement_xor_constraint(db_session: Session) -> None:
    seed_reference_data(db_session)
    ielts = db_session.scalar(select(Exam).where(Exam.code == "IELTS_ACADEMIC"))
    assert ielts is not None

    # Valid country_visa requirement
    valid_req = ExamRequirement(
        exam_id=ielts.id,
        scope_type="country_visa",
        country_code="GB",
        is_accepted=True,
        is_mandatory=True,
        min_overall_score=Decimal("5.5"),
    )
    db_session.add(valid_req)
    db_session.commit()

    # Invalid: missing target FK for scope_type='course'
    bad_req = ExamRequirement(
        exam_id=ielts.id,
        scope_type="course",
        country_code="GB",
    )
    db_session.add(bad_req)
    with pytest.raises(IntegrityError):
        db_session.commit()
    db_session.rollback()


def test_student_constraints_and_document_size_limit(db_session: Session) -> None:
    student = _make_user(db_session, "student1@example.test")
    profile = StudentProfile(user_id=student.id)
    db_session.add(profile)
    db_session.commit()
    assert profile.privacy_settings["share_budget_by_default"] is False
    assert profile.privacy_settings["share_documents_by_default"] is False

    # Oversized document rejected by DB CHECK (> 10 MB)
    oversized = Document(
        user_id=student.id,
        document_category="transcript",
        original_filename="big.pdf",
        storage_key=f"users/{student.id}/docs/{uuid.uuid4()}.pdf",
        mime_type="application/pdf",
        file_size_bytes=10 * 1024 * 1024 + 1,
        sha256_checksum="a" * 64,
    )
    db_session.add(oversized)
    with pytest.raises(IntegrityError):
        db_session.commit()
    db_session.rollback()

    # Invalid FX rate (same currency pair)
    same_fx = FxRate(
        base_currency="INR",
        quote_currency="INR",
        rate=Decimal("1.00000000"),
        rate_date=date(2026, 12, 25),
    )
    db_session.add(same_fx)
    with pytest.raises(IntegrityError):
        db_session.commit()
    db_session.rollback()


def test_user_isolation_and_cascade_vs_audit_retention(db_session: Session) -> None:
    seed_reference_data(db_session)
    de = db_session.get(Country, "DE")
    assert de is not None

    alice = _make_user(db_session, "alice@example.test")
    bob = _make_user(db_session, "bob@example.test")
    student_role = db_session.scalar(select(Role).where(Role.code == "student"))
    assert student_role is not None
    db_session.add(UserRole(user_id=alice.id, role_id=student_role.id))

    # Test-only university record (never production fact)
    uni = University(
        slug="test-uni-example",
        name="Test Fixture University",
        country_code="DE",
        verification_status="draft",
    )
    db_session.add(uni)
    db_session.flush()

    # Alice private records
    db_session.add(StudentProfile(user_id=alice.id, display_name="Alice"))
    db_session.add(
        AcademicRecord(user_id=alice.id, record_type="undergraduate", degree_name="BTech")
    )
    db_session.add(SavedItem(user_id=alice.id, entity_type="university", entity_id=uni.id))

    plan = FinancialPlan(
        user_id=alice.id,
        name="Alice Plan",
        country_code="DE",
        available_savings_amount=Decimal("500000.00"),
    )
    db_session.add(plan)
    db_session.flush()
    db_session.add(
        FinancialPlanItem(
            plan_id=plan.id,
            category="visa_fee",
            label="Test fee",
            amount=Decimal("75.00"),
            currency_code="EUR",
        )
    )

    app_rec = Application(user_id=alice.id, university_id=uni.id, user_status="planning")
    db_session.add(app_rec)
    db_session.flush()
    db_session.add(Task(user_id=alice.id, application_id=app_rec.id, title="Draft SOP"))

    doc = Document(
        user_id=alice.id,
        document_category="transcript",
        original_filename="transcript.pdf",
        storage_key=f"users/{alice.id}/docs/{uuid.uuid4()}.pdf",
        mime_type="application/pdf",
        file_size_bytes=2048,
        sha256_checksum="b" * 64,
    )
    db_session.add(doc)
    db_session.flush()
    db_session.add(ApplicationDocument(application_id=app_rec.id, document_id=doc.id))
    db_session.add(
        Notification(
            user_id=alice.id,
            notification_type="deadline_reminder",
            title="Upcoming deadline",
            body="Sign in to view your upcoming deadline.",
            idempotency_key=f"alice-deadline-{uuid.uuid4()}",
        )
    )

    # Bob mentor profile & conversation with Alice + append-only audit log by Alice
    db_session.add(MentorProfile(user_id=bob.id, headline="Test mentor", country_code="DE"))
    db_session.flush()
    req = MentorshipRequest(student_id=alice.id, mentor_id=bob.id, message_intro="Hi!")
    db_session.add(req)
    db_session.flush()
    assert req.shared_profile_fields == {}

    conv = Conversation(mentorship_request_id=req.id, student_id=alice.id, mentor_id=bob.id)
    db_session.add(conv)
    db_session.flush()
    db_session.add(Message(conversation_id=conv.id, sender_id=alice.id, body="Hello!"))

    audit = AdminAuditLog(
        actor_user_id=alice.id,
        actor_role="student",
        action="account.test_event",
        entity_type="user",
        entity_id=alice.id,
    )
    db_session.add(audit)
    db_session.commit()

    # Isolation check: Bob's scoped queries see ZERO of Alice's private records.
    assert (
        db_session.scalars(select(FinancialPlan).where(FinancialPlan.user_id == bob.id)).all() == []
    )
    assert db_session.scalars(select(Application).where(Application.user_id == bob.id)).all() == []
    assert db_session.scalars(select(Document).where(Document.user_id == bob.id)).all() == []
    assert db_session.scalars(select(Task).where(Task.user_id == bob.id)).all() == []

    # Self-block forbidden by CHECK
    db_session.add(UserBlock(blocker_id=bob.id, blocked_id=bob.id))
    with pytest.raises(IntegrityError):
        db_session.commit()
    db_session.rollback()

    # Delete Alice -> all private records CASCADE deleted, audit log retained with SET NULL actor.
    audit_id = audit.id
    alice_id = alice.id
    db_session.execute(text("DELETE FROM users WHERE id = :uid"), {"uid": alice_id.hex})
    db_session.commit()
    db_session.expire_all()

    assert db_session.get(StudentProfile, alice_id) is None
    assert (
        db_session.scalars(select(FinancialPlan).where(FinancialPlan.user_id == alice_id)).all()
        == []
    )
    assert db_session.scalars(select(FinancialPlanItem)).all() == []
    assert (
        db_session.scalars(select(Application).where(Application.user_id == alice_id)).all() == []
    )
    assert db_session.scalars(select(Document).where(Document.user_id == alice_id)).all() == []
    assert (
        db_session.scalars(select(Notification).where(Notification.user_id == alice_id)).all() == []
    )

    retained_audit = db_session.get(AdminAuditLog, audit_id)
    assert retained_audit is not None
    assert retained_audit.actor_user_id is None
    assert retained_audit.action == "account.test_event"
