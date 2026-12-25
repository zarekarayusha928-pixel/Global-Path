"""Private Document Vault metadata and M:N application link models."""

from __future__ import annotations

import uuid
from datetime import datetime

from sqlalchemy import (
    BigInteger,
    Boolean,
    CheckConstraint,
    DateTime,
    ForeignKey,
    Index,
    String,
    Uuid,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base
from app.core.db_types import TimestampMixin, UUIDPrimaryKeyMixin, sql_in

DOCUMENT_CATEGORIES = (
    "transcript",
    "degree_certificate",
    "sop",
    "lor",
    "resume_cv",
    "financial_checklist",
    "bank_statement_reference",
    "admission_letter",
    "passport_copy",
    "exam_scorecard",
    "mentor_verification_proof",
    "other",
)
SCAN_STATUSES = ("pending", "clean", "flagged", "not_scanned")
MAX_DOCUMENT_BYTES = 10 * 1024 * 1024  # 10 MB


class Document(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    """Metadata only — encrypted binary content lives in non-public object storage."""

    __tablename__ = "documents"
    __table_args__ = (
        CheckConstraint(
            f"document_category IN {sql_in(DOCUMENT_CATEGORIES)}",
            name="document_category",
        ),
        CheckConstraint(
            f"file_size_bytes > 0 AND file_size_bytes <= {MAX_DOCUMENT_BYTES}",
            name="file_size_limit",
        ),
        CheckConstraint(f"scan_status IN {sql_in(SCAN_STATUSES)}", name="scan_status"),
        Index("ix_documents_user_category", "user_id", "document_category"),
    )

    user_id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
    )
    document_category: Mapped[str] = mapped_column(String(40), nullable=False)
    # Sanitized display name only — NEVER used as a filesystem/storage path.
    original_filename: Mapped[str] = mapped_column(String(255), nullable=False)
    # Random UUID object key in private encrypted storage — NEVER a public URL.
    storage_key: Mapped[str] = mapped_column(String(255), nullable=False, unique=True)
    mime_type: Mapped[str] = mapped_column(String(120), nullable=False)
    file_size_bytes: Mapped[int] = mapped_column(BigInteger, nullable=False)
    sha256_checksum: Mapped[str] = mapped_column(String(64), nullable=False)
    is_sensitive_proof: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
    scan_status: Mapped[str] = mapped_column(String(20), nullable=False, default="pending")
    deleted_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))


class ApplicationDocument(Base):
    """M:N attachment link allowing reusable documents across multiple applications."""

    __tablename__ = "application_documents"

    application_id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("applications.id", ondelete="CASCADE"),
        primary_key=True,
    )
    document_id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("documents.id", ondelete="CASCADE"),
        primary_key=True,
    )
    linked_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
    )
