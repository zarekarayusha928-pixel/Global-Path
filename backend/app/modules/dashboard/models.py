"""Public contact and student feedback submission ORM model."""

from __future__ import annotations

import uuid

from sqlalchemy import CheckConstraint, ForeignKey, Index, String, Text, Uuid
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base
from app.core.db_types import CreatedAtMixin, UUIDPrimaryKeyMixin, sql_in

FEEDBACK_CATEGORIES = ("general", "bug_report", "data_correction", "feature_idea", "privacy")
FEEDBACK_STATUSES = ("new", "reviewed", "resolved")


class FeedbackMessage(UUIDPrimaryKeyMixin, CreatedAtMixin, Base):
    __tablename__ = "feedback_messages"
    __table_args__ = (
        CheckConstraint(f"category IN {sql_in(FEEDBACK_CATEGORIES)}", name="category"),
        CheckConstraint(f"status IN {sql_in(FEEDBACK_STATUSES)}", name="status"),
        Index("ix_feedback_messages_status_created", "status", "created_at"),
    )

    user_id: Mapped[uuid.UUID | None] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("users.id", ondelete="SET NULL"),
    )
    name: Mapped[str] = mapped_column(String(120), nullable=False)
    email: Mapped[str] = mapped_column(String(320), nullable=False)
    category: Mapped[str] = mapped_column(String(32), nullable=False, default="general")
    message: Mapped[str] = mapped_column(Text, nullable=False)
    status: Mapped[str] = mapped_column(String(20), nullable=False, default="new")
