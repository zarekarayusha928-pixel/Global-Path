"""Private student profile, preferred countries, academic records, and exam attempt models."""

from __future__ import annotations

import uuid
from datetime import date, datetime
from decimal import Decimal
from typing import Any

from sqlalchemy import (
    Boolean,
    CheckConstraint,
    Date,
    DateTime,
    ForeignKey,
    Index,
    Integer,
    Numeric,
    String,
    Text,
    Uuid,
)
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base
from app.core.db_types import (
    DEFAULT_NOTIFICATION_PREFERENCES,
    DEFAULT_PRIVACY_SETTINGS,
    JSONType,
    TimestampMixin,
    UUIDPrimaryKeyMixin,
    sql_in,
)

ACADEMIC_RECORD_TYPES = ("secondary", "undergraduate", "postgraduate", "diploma", "other")
STUDENT_EXAM_STATUSES = ("not_started", "planned", "taken", "expired")
ENGLISH_EXAM_SUMMARY_STATUSES = ("not_started", "preparing", "booked", "taken", "exempt_unsure")
APPLICATION_PROGRESS_STAGES = (
    "exploring",
    "shortlisting",
    "preparing_exams",
    "preparing_documents",
    "applying",
    "awaiting_decisions",
    "admitted_visa_prep",
)


class StudentProfile(TimestampMixin, Base):
    """Strict 1:1 private student profile defaulting all sensitive fields to private."""

    __tablename__ = "student_profiles"
    __table_args__ = (
        CheckConstraint(
            "approx_budget_amount IS NULL OR approx_budget_amount >= 0",
            name="budget_non_neg",
        ),
        CheckConstraint(
            "approx_budget_max_amount IS NULL OR approx_budget_max_amount >= 0",
            name="budget_max_non_neg",
        ),
        CheckConstraint(
            "approx_budget_amount IS NULL OR approx_budget_max_amount IS NULL "
            "OR approx_budget_max_amount >= approx_budget_amount",
            name="budget_range_valid",
        ),
        CheckConstraint(
            f"english_exam_status IN {sql_in(ENGLISH_EXAM_SUMMARY_STATUSES)}",
            name="english_exam_status",
        ),
        CheckConstraint(
            f"application_progress_stage IN {sql_in(APPLICATION_PROGRESS_STAGES)}",
            name="application_progress_stage",
        ),
        CheckConstraint(
            "target_intake_year IS NULL OR target_intake_year BETWEEN 2024 AND 2100",
            name="intake_year_range",
        ),
    )

    user_id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("users.id", ondelete="CASCADE"),
        primary_key=True,
    )
    display_name: Mapped[str | None] = mapped_column(String(120))
    phone_number: Mapped[str | None] = mapped_column(String(32))
    current_education_level: Mapped[str | None] = mapped_column(String(64))
    preferred_currency: Mapped[str] = mapped_column(String(3), nullable=False, default="INR")
    home_country_code: Mapped[str | None] = mapped_column(
        String(2),
        ForeignKey("countries.code", ondelete="SET NULL"),
    )
    intended_degree_level: Mapped[str | None] = mapped_column(String(32))
    intended_subject: Mapped[str | None] = mapped_column(String(120))
    target_intake_term: Mapped[str | None] = mapped_column(String(24))
    target_intake_year: Mapped[int | None] = mapped_column(Integer)
    approx_budget_amount: Mapped[Decimal | None] = mapped_column(Numeric(14, 2))
    approx_budget_max_amount: Mapped[Decimal | None] = mapped_column(Numeric(14, 2))
    approx_budget_currency: Mapped[str | None] = mapped_column(String(3))
    english_exam_status: Mapped[str] = mapped_column(
        String(24),
        nullable=False,
        default="not_started",
    )
    application_progress_stage: Mapped[str] = mapped_column(
        String(32),
        nullable=False,
        default="exploring",
    )
    privacy_settings: Mapped[dict[str, Any]] = mapped_column(
        JSONType,
        nullable=False,
        default=lambda: dict(DEFAULT_PRIVACY_SETTINGS),
    )
    notification_preferences: Mapped[dict[str, Any]] = mapped_column(
        JSONType,
        nullable=False,
        default=lambda: dict(DEFAULT_NOTIFICATION_PREFERENCES),
    )
    onboarding_completed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))


class StudentPreferredCountry(Base):
    __tablename__ = "student_preferred_countries"
    __table_args__ = (CheckConstraint("priority_rank >= 1", name="rank_positive"),)

    user_id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("users.id", ondelete="CASCADE"),
        primary_key=True,
    )
    country_code: Mapped[str] = mapped_column(
        String(2),
        ForeignKey("countries.code", ondelete="RESTRICT"),
        primary_key=True,
    )
    priority_rank: Mapped[int] = mapped_column(Integer, nullable=False, default=1)


class AcademicRecord(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "academic_records"
    __table_args__ = (
        CheckConstraint(f"record_type IN {sql_in(ACADEMIC_RECORD_TYPES)}", name="record_type"),
        CheckConstraint("duration_years IS NULL OR duration_years > 0", name="duration_positive"),
        CheckConstraint("score_value IS NULL OR score_value >= 0", name="score_non_neg"),
        CheckConstraint("score_max IS NULL OR score_max > 0", name="score_max_positive"),
        CheckConstraint("backlogs_count IS NULL OR backlogs_count >= 0", name="backlogs_non_neg"),
        Index("ix_academic_records_user", "user_id"),
    )

    user_id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
    )
    record_type: Mapped[str] = mapped_column(String(24), nullable=False)
    degree_name: Mapped[str] = mapped_column(String(160), nullable=False)
    institution_name: Mapped[str | None] = mapped_column(String(200))
    field_of_study: Mapped[str | None] = mapped_column(String(120))
    country_code: Mapped[str | None] = mapped_column(
        String(2),
        ForeignKey("countries.code", ondelete="SET NULL"),
    )
    duration_years: Mapped[Decimal | None] = mapped_column(Numeric(3, 1))
    completion_year: Mapped[int | None] = mapped_column(Integer)
    grading_scale: Mapped[str | None] = mapped_column(String(40))
    score_value: Mapped[Decimal | None] = mapped_column(Numeric(6, 2))
    score_max: Mapped[Decimal | None] = mapped_column(Numeric(6, 2))
    backlogs_count: Mapped[int | None] = mapped_column(Integer)
    is_primary: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
    is_private: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)


class StudentExamRecord(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "student_exam_records"
    __table_args__ = (
        CheckConstraint(f"status IN {sql_in(STUDENT_EXAM_STATUSES)}", name="status"),
        CheckConstraint(
            "overall_score IS NULL OR overall_score >= 0",
            name="overall_score_non_neg",
        ),
        Index("ix_student_exam_records_user_exam", "user_id", "exam_id"),
    )

    user_id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
    )
    exam_id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("exams.id", ondelete="RESTRICT"),
        nullable=False,
    )
    status: Mapped[str] = mapped_column(String(24), nullable=False, default="not_started")
    planned_or_taken_date: Mapped[date | None] = mapped_column(Date)
    overall_score: Mapped[Decimal | None] = mapped_column(Numeric(6, 2))
    section_scores: Mapped[dict[str, Any] | None] = mapped_column(JSONType)
    notes: Mapped[str | None] = mapped_column(Text)
