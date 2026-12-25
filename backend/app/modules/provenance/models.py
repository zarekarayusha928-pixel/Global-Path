"""Data provenance registry, verification history, and immutable admin audit logs."""

from __future__ import annotations

import uuid
from datetime import datetime
from typing import Any

from sqlalchemy import Boolean, CheckConstraint, DateTime, ForeignKey, Index, String, Text, Uuid
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base
from app.core.db_types import (
    RELIABILITY_LABELS,
    VERIFICATION_STATUSES,
    CreatedAtMixin,
    JSONType,
    TimestampMixin,
    UUIDPrimaryKeyMixin,
    sql_in,
)

SOURCE_TYPES = (
    "government_immigration",
    "government_education",
    "credential_evaluation",
    "university_official",
    "scholarship_body",
    "exam_provider",
    "central_bank_fx",
    "application_portal",
    "internal_policy",
)


class DataSource(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "data_sources"
    __table_args__ = (
        CheckConstraint(f"source_type IN {sql_in(SOURCE_TYPES)}", name="source_type"),
        CheckConstraint(
            f"reliability_classification IN {sql_in(RELIABILITY_LABELS)}",
            name="reliability_classification",
        ),
        CheckConstraint(
            f"verification_status IN {sql_in(VERIFICATION_STATUSES)}",
            name="verification_status",
        ),
        # Non-decorative verification rule: verified requires reviewer + last_checked_at.
        CheckConstraint(
            "verification_status <> 'verified' OR "
            "(reviewed_by_id IS NOT NULL AND last_checked_at IS NOT NULL)",
            name="verified_requires_review",
        ),
        Index("ix_data_sources_status_review_due", "verification_status", "next_review_due_at"),
        Index("ix_data_sources_country_type", "country_code", "source_type"),
    )

    url: Mapped[str] = mapped_column(String(2048), nullable=False, unique=True)
    title: Mapped[str] = mapped_column(String(300), nullable=False)
    publisher_name: Mapped[str] = mapped_column(String(200), nullable=False)
    source_type: Mapped[str] = mapped_column(String(40), nullable=False)
    country_code: Mapped[str | None] = mapped_column(
        String(2),
        ForeignKey("countries.code", ondelete="SET NULL"),
    )
    applicable_intake: Mapped[str | None] = mapped_column(String(40))
    reliability_classification: Mapped[str] = mapped_column(
        String(32),
        nullable=False,
        default="unverified",
    )
    verification_status: Mapped[str] = mapped_column(
        String(24),
        nullable=False,
        default="needs_review",
    )
    last_checked_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    next_review_due_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    reviewed_by_id: Mapped[uuid.UUID | None] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("users.id", ondelete="SET NULL"),
    )
    notes: Mapped[str | None] = mapped_column(Text)
    is_active: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)


class VerificationHistory(UUIDPrimaryKeyMixin, CreatedAtMixin, Base):
    """Append-only record of content verification state transitions."""

    __tablename__ = "verification_history"
    __table_args__ = (
        CheckConstraint(
            f"new_status IN {sql_in(VERIFICATION_STATUSES)}",
            name="new_status",
        ),
        CheckConstraint(
            f"reliability_label IN {sql_in(RELIABILITY_LABELS)}",
            name="reliability_label",
        ),
        Index(
            "ix_verification_history_entity_created",
            "entity_type",
            "entity_id",
            "created_at",
        ),
    )

    entity_type: Mapped[str] = mapped_column(String(64), nullable=False)
    entity_id: Mapped[uuid.UUID] = mapped_column(Uuid(as_uuid=True), nullable=False)
    source_id: Mapped[uuid.UUID | None] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("data_sources.id", ondelete="SET NULL"),
    )
    previous_status: Mapped[str | None] = mapped_column(String(24))
    new_status: Mapped[str] = mapped_column(String(24), nullable=False)
    reliability_label: Mapped[str] = mapped_column(String(32), nullable=False)
    reviewed_by_id: Mapped[uuid.UUID | None] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("users.id", ondelete="SET NULL"),
    )
    reason: Mapped[str | None] = mapped_column(Text)
    snapshot_meta: Mapped[dict[str, Any] | None] = mapped_column(JSONType)


class AdminAuditLog(UUIDPrimaryKeyMixin, CreatedAtMixin, Base):
    """Append-only governance and security audit log (never stores secrets or raw PII)."""

    __tablename__ = "admin_audit_logs"
    __table_args__ = (
        Index("ix_admin_audit_logs_actor_created", "actor_user_id", "created_at"),
        Index("ix_admin_audit_logs_entity", "entity_type", "entity_id"),
        Index("ix_admin_audit_logs_action", "action"),
    )

    actor_user_id: Mapped[uuid.UUID | None] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("users.id", ondelete="SET NULL"),
    )
    actor_role: Mapped[str] = mapped_column(String(40), nullable=False)
    action: Mapped[str] = mapped_column(String(100), nullable=False)
    entity_type: Mapped[str] = mapped_column(String(64), nullable=False)
    entity_id: Mapped[uuid.UUID | None] = mapped_column(Uuid(as_uuid=True))
    reason: Mapped[str | None] = mapped_column(Text)
    diff_summary: Mapped[dict[str, Any] | None] = mapped_column(JSONType)
    request_id: Mapped[str | None] = mapped_column(String(80))
    ip_hash: Mapped[str | None] = mapped_column(String(64))
