"""Private student application manager and unified tasks/deadlines ORM models."""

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
    String,
    Text,
    Uuid,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base
from app.core.db_types import TimestampMixin, UUIDPrimaryKeyMixin, sql_in

APP_USER_STATUSES = (
    "researching",
    "planning",
    "in_progress",
    "submitted_self_reported",
    "offer_received_self_reported",
    "declined_self_reported",
    "withdrawn",
    "archived",
)
SOP_STATUSES = ("not_started", "drafting", "reviewing", "ready")
LOR_STATUSES = ("not_started", "requested", "in_progress", "received")
TASK_CATEGORIES = (
    "application",
    "sop",
    "lor",
    "exam",
    "scholarship",
    "finance",
    "visa",
    "prerequisite",
    "general",
)
TASK_PRIORITIES = ("low", "medium", "high")
TASK_STATUSES = ("todo", "in_progress", "completed", "skipped")


class Application(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    """Private university application record (status is strictly user-entered)."""

    __tablename__ = "applications"
    __table_args__ = (
        CheckConstraint(f"user_status IN {sql_in(APP_USER_STATUSES)}", name="user_status"),
        CheckConstraint(f"sop_status IN {sql_in(SOP_STATUSES)}", name="sop_status"),
        CheckConstraint(f"lor_status IN {sql_in(LOR_STATUSES)}", name="lor_status"),
        Index("ix_applications_user_archived", "user_id", "is_archived"),
        Index("ix_applications_deadline", "application_deadline_date"),
    )

    user_id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
    )
    university_id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("universities.id", ondelete="RESTRICT"),
        nullable=False,
    )
    course_id: Mapped[uuid.UUID | None] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("courses.id", ondelete="SET NULL"),
    )
    intake_id: Mapped[uuid.UUID | None] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("intakes.id", ondelete="SET NULL"),
    )
    target_intake_label: Mapped[str | None] = mapped_column(String(80))
    user_status: Mapped[str] = mapped_column(String(36), nullable=False, default="planning")
    application_deadline_date: Mapped[date | None] = mapped_column(Date)
    sop_status: Mapped[str] = mapped_column(String(24), nullable=False, default="not_started")
    lor_status: Mapped[str] = mapped_column(String(24), nullable=False, default="not_started")
    notes: Mapped[str | None] = mapped_column(Text)
    is_archived: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)

    tasks: Mapped[list[Task]] = relationship(
        back_populates="application",
        cascade="all, delete-orphan",
    )


class Task(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    """Unified private task & deadline tracker (application, scholarship, visa, finance, gaps)."""

    __tablename__ = "tasks"
    __table_args__ = (
        CheckConstraint(f"category IN {sql_in(TASK_CATEGORIES)}", name="category"),
        CheckConstraint(f"priority IN {sql_in(TASK_PRIORITIES)}", name="priority"),
        CheckConstraint(f"status IN {sql_in(TASK_STATUSES)}", name="status"),
        Index("ix_tasks_user_status_due", "user_id", "status", "due_date"),
        Index("ix_tasks_application", "application_id"),
    )

    user_id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
    )
    application_id: Mapped[uuid.UUID | None] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("applications.id", ondelete="CASCADE"),
    )
    scholarship_id: Mapped[uuid.UUID | None] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("scholarships.id", ondelete="SET NULL"),
    )
    category: Mapped[str] = mapped_column(String(24), nullable=False, default="general")
    title: Mapped[str] = mapped_column(String(200), nullable=False)
    description: Mapped[str | None] = mapped_column(Text)
    due_date: Mapped[date | None] = mapped_column(Date)
    priority: Mapped[str] = mapped_column(String(16), nullable=False, default="medium")
    status: Mapped[str] = mapped_column(String(20), nullable=False, default="todo")
    source_module: Mapped[str | None] = mapped_column(String(40))
    completed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))

    application: Mapped[Application | None] = relationship(back_populates="tasks")
