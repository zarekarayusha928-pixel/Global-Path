"""Country visa requirements, checklist templates, and private student progress models."""

from __future__ import annotations

import uuid
from datetime import date, datetime

from sqlalchemy import (
    Boolean,
    CheckConstraint,
    Date,
    DateTime,
    ForeignKey,
    Index,
    Integer,
    String,
    Text,
    Uuid,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base
from app.core.db_types import VERIFICATION_STATUSES, TimestampMixin, UUIDPrimaryKeyMixin, sql_in

VISA_STAGES = (
    "prerequisite",
    "admission",
    "financial_proof",
    "application_submission",
    "biometrics_interview",
    "pre_departure",
)
CHECKLIST_ITEM_STATUSES = ("todo", "in_progress", "completed", "not_applicable")


class VisaRequirement(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "visa_requirements"
    __table_args__ = (
        CheckConstraint(
            f"verification_status IN {sql_in(VERIFICATION_STATUSES)}",
            name="verification_status",
        ),
        Index("ix_visa_requirements_country_published", "country_code", "is_published"),
    )

    country_code: Mapped[str] = mapped_column(
        String(2),
        ForeignKey("countries.code", ondelete="RESTRICT"),
        nullable=False,
    )
    visa_name: Mapped[str] = mapped_column(String(160), nullable=False)
    visa_category_code: Mapped[str | None] = mapped_column(String(40))
    summary: Mapped[str | None] = mapped_column(Text)
    processing_time_note: Mapped[str | None] = mapped_column(String(200))
    work_rights_summary: Mapped[str | None] = mapped_column(Text)
    official_portal_url: Mapped[str] = mapped_column(String(2048), nullable=False)
    source_id: Mapped[uuid.UUID | None] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("data_sources.id", ondelete="SET NULL"),
    )
    proof_of_funds_rule_id: Mapped[uuid.UUID | None] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("proof_of_funds_rules.id", ondelete="SET NULL"),
    )
    verification_status: Mapped[str] = mapped_column(
        String(24),
        nullable=False,
        default="needs_review",
    )
    last_checked_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    next_review_due_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    is_published: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)

    checklist_templates: Mapped[list[VisaChecklistTemplate]] = relationship(
        back_populates="visa_requirement",
        cascade="all, delete-orphan",
    )


class VisaChecklistTemplate(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "visa_checklist_templates"
    __table_args__ = (
        CheckConstraint(f"stage IN {sql_in(VISA_STAGES)}", name="stage"),
        Index("ix_visa_checklist_templates_visa_order", "visa_requirement_id", "sort_order"),
    )

    visa_requirement_id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("visa_requirements.id", ondelete="CASCADE"),
        nullable=False,
    )
    stage: Mapped[str] = mapped_column(String(32), nullable=False)
    title: Mapped[str] = mapped_column(String(200), nullable=False)
    description: Mapped[str | None] = mapped_column(Text)
    lead_time_days_before_intake: Mapped[int | None] = mapped_column(Integer)
    is_mandatory: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)
    sort_order: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    source_id: Mapped[uuid.UUID | None] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("data_sources.id", ondelete="SET NULL"),
    )

    visa_requirement: Mapped[VisaRequirement] = relationship(back_populates="checklist_templates")


class StudentVisaChecklistItem(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    """Private per-student visa readiness checklist progress."""

    __tablename__ = "student_visa_checklist_items"
    __table_args__ = (
        CheckConstraint(f"status IN {sql_in(CHECKLIST_ITEM_STATUSES)}", name="status"),
        Index(
            "ix_student_visa_items_user_visa_status",
            "user_id",
            "visa_requirement_id",
            "status",
        ),
    )

    user_id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
    )
    visa_requirement_id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("visa_requirements.id", ondelete="RESTRICT"),
        nullable=False,
    )
    template_id: Mapped[uuid.UUID | None] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("visa_checklist_templates.id", ondelete="SET NULL"),
    )
    title: Mapped[str] = mapped_column(String(200), nullable=False)
    status: Mapped[str] = mapped_column(String(20), nullable=False, default="todo")
    due_date: Mapped[date | None] = mapped_column(Date)
    notes: Mapped[str | None] = mapped_column(Text)
    completed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
