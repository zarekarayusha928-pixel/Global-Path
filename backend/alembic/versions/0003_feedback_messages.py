"""Add feedback_messages table for honest Contact & Feedback persistence.

Revision ID: 0003_feedback_messages
Revises: 0002_profile_fields
Create Date: 2026-12-26
"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "0003_feedback_messages"
down_revision: str | None = "0002_profile_fields"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.create_table(
        "feedback_messages",
        sa.Column("user_id", sa.Uuid(), nullable=True),
        sa.Column("name", sa.String(length=120), nullable=False),
        sa.Column("email", sa.String(length=320), nullable=False),
        sa.Column("category", sa.String(length=32), nullable=False),
        sa.Column("message", sa.Text(), nullable=False),
        sa.Column("status", sa.String(length=20), nullable=False),
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_feedback_messages")),
        sa.CheckConstraint(
            "category IN ('general', 'bug_report', 'data_correction', 'feature_idea', 'privacy')",
            name=op.f("ck_feedback_messages_category"),
        ),
        sa.CheckConstraint(
            "status IN ('new', 'reviewed', 'resolved')",
            name=op.f("ck_feedback_messages_status"),
        ),
        sa.ForeignKeyConstraint(
            ["user_id"],
            ["users.id"],
            name=op.f("fk_feedback_messages_user_id_users"),
            ondelete="SET NULL",
        ),
    )
    op.create_index(
        op.f("ix_feedback_messages_status_created"),
        "feedback_messages",
        ["status", "created_at"],
        unique=False,
    )


def downgrade() -> None:
    op.drop_index(op.f("ix_feedback_messages_status_created"), table_name="feedback_messages")
    op.drop_table("feedback_messages")
