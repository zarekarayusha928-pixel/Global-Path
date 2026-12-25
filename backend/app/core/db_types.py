"""Shared SQLAlchemy column types, mixins, and domain CHECK value constants."""

from __future__ import annotations

import uuid
from datetime import datetime

from sqlalchemy import JSON, DateTime, Uuid, func
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column

# Emits native JSONB on PostgreSQL while remaining portable for SQLite unit tests.
JSONType = JSON().with_variant(JSONB(), "postgresql")

# Standardized reliability classifications (PRD Section 4).
RELIABILITY_LABELS = (
    "official_source",
    "verified_by_globalpath",
    "estimated_cost",
    "student_experience",
    "unverified",
)

VERIFICATION_STATUSES = (
    "draft",
    "needs_review",
    "verified",
    "expired",
    "archived",
)

DEFAULT_PRIVACY_SETTINGS: dict[str, bool] = {
    "share_academics_by_default": False,
    "share_budget_by_default": False,
    "share_exam_scores_by_default": False,
    "share_applications_by_default": False,
    "share_documents_by_default": False,
    "allow_mentor_messages": True,
}

DEFAULT_NOTIFICATION_PREFERENCES: dict[str, bool] = {
    "in_app_deadlines": True,
    "in_app_stale_sources": True,
    "in_app_mentorship": True,
    "email_deadlines": False,
    "email_stale_sources": False,
    "email_mentorship": False,
}


def sql_in(values: tuple[str, ...]) -> str:
    """Render a safe SQL string-literal tuple for static CHECK constraints."""
    quoted = ", ".join(f"'{v}'" for v in values)
    return f"({quoted})"


class UUIDPrimaryKeyMixin:
    """Application-generated UUID primary key (no pgcrypto extension required)."""

    id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
    )


class CreatedAtMixin:
    """Timestamp mixin for append-only records (audit logs, verification history, joins)."""

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
    )


class TimestampMixin(CreatedAtMixin):
    """Standard created_at / updated_at UTC timestamps."""

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
        onupdate=func.now(),
    )
