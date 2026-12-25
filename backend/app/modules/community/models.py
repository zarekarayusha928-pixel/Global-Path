"""Mentorship, opt-in requests, participant-only conversations/messages, blocks, and reports."""

from __future__ import annotations

import uuid
from datetime import datetime
from typing import Any

from sqlalchemy import (
    Boolean,
    CheckConstraint,
    DateTime,
    ForeignKey,
    Index,
    Integer,
    String,
    Text,
    Uuid,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base
from app.core.db_types import CreatedAtMixin, JSONType, TimestampMixin, UUIDPrimaryKeyMixin, sql_in

MENTOR_VERIFICATION_STATUSES = ("unverified", "pending", "verified", "rejected", "revoked")
REQUEST_STATUSES = ("pending", "accepted", "declined", "cancelled", "ended")
CONVERSATION_STATUSES = ("active", "closed", "blocked")
REPORT_TARGET_TYPES = ("mentor_profile", "message", "user", "data_source", "ai_response")
REPORT_STATUSES = ("open", "under_review", "resolved", "dismissed")


class MentorProfile(TimestampMixin, Base):
    __tablename__ = "mentor_profiles"
    __table_args__ = (
        CheckConstraint(
            f"verification_status IN {sql_in(MENTOR_VERIFICATION_STATUSES)}",
            name="verification_status",
        ),
        # Non-decorative verification: verified mentor requires real reviewer + timestamp.
        CheckConstraint(
            "verification_status <> 'verified' OR "
            "(verified_by_id IS NOT NULL AND verified_at IS NOT NULL)",
            name="verified_requires_reviewer",
        ),
        Index(
            "ix_mentor_profiles_country_status",
            "country_code",
            "verification_status",
            "is_accepting_requests",
        ),
    )

    user_id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("users.id", ondelete="CASCADE"),
        primary_key=True,
    )
    headline: Mapped[str] = mapped_column(String(180), nullable=False)
    bio: Mapped[str | None] = mapped_column(Text)
    country_code: Mapped[str] = mapped_column(
        String(2),
        ForeignKey("countries.code", ondelete="RESTRICT"),
        nullable=False,
    )
    university_id: Mapped[uuid.UUID | None] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("universities.id", ondelete="SET NULL"),
    )
    program_name: Mapped[str | None] = mapped_column(String(160))
    intake_year: Mapped[int | None] = mapped_column(Integer)
    languages_spoken: Mapped[list[str] | None] = mapped_column(JSONType)
    is_accepting_requests: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
    verification_status: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
        default="unverified",
    )
    # Private admin-only proof document — NEVER exposed in public mentor DTOs.
    verification_proof_document_id: Mapped[uuid.UUID | None] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("documents.id", ondelete="SET NULL"),
    )
    verified_by_id: Mapped[uuid.UUID | None] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("users.id", ondelete="SET NULL"),
    )
    verified_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    verification_note: Mapped[str | None] = mapped_column(Text)


class MentorshipRequest(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "mentorship_requests"
    __table_args__ = (
        CheckConstraint("student_id <> mentor_id", name="distinct_participants"),
        CheckConstraint(f"status IN {sql_in(REQUEST_STATUSES)}", name="status"),
        Index("ix_mentorship_requests_mentor_status", "mentor_id", "status"),
        Index("ix_mentorship_requests_student_status", "student_id", "status"),
    )

    student_id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
    )
    mentor_id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("mentor_profiles.user_id", ondelete="CASCADE"),
        nullable=False,
    )
    message_intro: Mapped[str] = mapped_column(Text, nullable=False)
    # Explicit opt-in snapshot ONLY — defaults empty so zero private data leaks.
    shared_profile_fields: Mapped[dict[str, Any]] = mapped_column(
        JSONType,
        nullable=False,
        default=dict,
    )
    status: Mapped[str] = mapped_column(String(20), nullable=False, default="pending")
    responded_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))


class Conversation(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    """Participant-only private mentorship thread."""

    __tablename__ = "conversations"
    __table_args__ = (
        CheckConstraint("student_id <> mentor_id", name="distinct_participants"),
        CheckConstraint(f"status IN {sql_in(CONVERSATION_STATUSES)}", name="status"),
        Index("ix_conversations_student", "student_id"),
        Index("ix_conversations_mentor", "mentor_id"),
    )

    mentorship_request_id: Mapped[uuid.UUID | None] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("mentorship_requests.id", ondelete="SET NULL"),
        unique=True,
    )
    student_id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
    )
    mentor_id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
    )
    status: Mapped[str] = mapped_column(String(20), nullable=False, default="active")
    last_message_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))

    messages: Mapped[list[Message]] = relationship(
        back_populates="conversation",
        cascade="all, delete-orphan",
    )


class Message(UUIDPrimaryKeyMixin, CreatedAtMixin, Base):
    __tablename__ = "messages"
    __table_args__ = (Index("ix_messages_conversation_created", "conversation_id", "created_at"),)

    conversation_id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("conversations.id", ondelete="CASCADE"),
        nullable=False,
    )
    # SET NULL preserves thread integrity without retaining deleted sender identity.
    sender_id: Mapped[uuid.UUID | None] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("users.id", ondelete="SET NULL"),
    )
    body: Mapped[str] = mapped_column(Text, nullable=False)
    is_flagged: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
    read_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    deleted_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))

    conversation: Mapped[Conversation] = relationship(back_populates="messages")


class UserBlock(Base):
    """Bidirectional interaction block checked server-side on requests & messaging."""

    __tablename__ = "user_blocks"
    __table_args__ = (CheckConstraint("blocker_id <> blocked_id", name="not_self"),)

    blocker_id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("users.id", ondelete="CASCADE"),
        primary_key=True,
    )
    blocked_id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("users.id", ondelete="CASCADE"),
        primary_key=True,
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
    )


class ContentReport(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    """Moderation and inaccurate-data/AI report queue record."""

    __tablename__ = "content_reports"
    __table_args__ = (
        CheckConstraint(f"target_type IN {sql_in(REPORT_TARGET_TYPES)}", name="target_type"),
        CheckConstraint(f"status IN {sql_in(REPORT_STATUSES)}", name="status"),
        Index("ix_content_reports_status_target", "status", "target_type", "created_at"),
    )

    reporter_id: Mapped[uuid.UUID | None] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("users.id", ondelete="SET NULL"),
    )
    target_type: Mapped[str] = mapped_column(String(32), nullable=False)
    target_id: Mapped[uuid.UUID] = mapped_column(Uuid(as_uuid=True), nullable=False)
    reason_code: Mapped[str] = mapped_column(String(48), nullable=False)
    details: Mapped[str | None] = mapped_column(Text)
    status: Mapped[str] = mapped_column(String(20), nullable=False, default="open")
    resolved_by_id: Mapped[uuid.UUID | None] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("users.id", ondelete="SET NULL"),
    )
    resolution_note: Mapped[str | None] = mapped_column(Text)
    resolved_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
