"""In-app and email reminder notification ORM model (never stores sensitive student details)."""

from __future__ import annotations

import uuid
from datetime import datetime

from sqlalchemy import CheckConstraint, DateTime, ForeignKey, Index, String, Text, Uuid
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base
from app.core.db_types import CreatedAtMixin, UUIDPrimaryKeyMixin, sql_in

NOTIFICATION_TYPES = (
    "deadline_reminder",
    "stale_source_alert",
    "mentorship_request",
    "mentorship_reply",
    "verification_update",
    "system_notice",
)
NOTIFICATION_CHANNELS = ("in_app", "email")
DELIVERY_STATUSES = ("pending", "sent", "failed", "skipped")


class Notification(UUIDPrimaryKeyMixin, CreatedAtMixin, Base):
    __tablename__ = "notifications"
    __table_args__ = (
        CheckConstraint(
            f"notification_type IN {sql_in(NOTIFICATION_TYPES)}",
            name="notification_type",
        ),
        CheckConstraint(f"channel IN {sql_in(NOTIFICATION_CHANNELS)}", name="channel"),
        CheckConstraint(
            f"delivery_status IN {sql_in(DELIVERY_STATUSES)}",
            name="delivery_status",
        ),
        Index("ix_notifications_user_read_created", "user_id", "read_at", "created_at"),
    )

    user_id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
    )
    notification_type: Mapped[str] = mapped_column(String(32), nullable=False)
    title: Mapped[str] = mapped_column(String(180), nullable=False)
    # Safe summary only — never include GPA, bank amounts, or private message content.
    body: Mapped[str] = mapped_column(Text, nullable=False)
    action_url: Mapped[str | None] = mapped_column(String(512))
    related_entity_type: Mapped[str | None] = mapped_column(String(48))
    related_entity_id: Mapped[uuid.UUID | None] = mapped_column(Uuid(as_uuid=True))
    idempotency_key: Mapped[str | None] = mapped_column(String(160), unique=True)
    channel: Mapped[str] = mapped_column(String(16), nullable=False, default="in_app")
    delivery_status: Mapped[str] = mapped_column(String(16), nullable=False, default="sent")
    read_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
