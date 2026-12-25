"""Add Phase 07 student profile fields (contact, education, budget range, exam/progress status).

Revision ID: 0002_profile_fields
Revises: 0001_initial_schema
Create Date: 2026-12-25
"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "0002_profile_fields"
down_revision: str | None = "0001_initial_schema"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    with op.batch_alter_table("student_profiles") as batch_op:
        batch_op.add_column(sa.Column("phone_number", sa.String(length=32), nullable=True))
        batch_op.add_column(
            sa.Column("current_education_level", sa.String(length=64), nullable=True)
        )
        batch_op.add_column(
            sa.Column(
                "approx_budget_max_amount",
                sa.Numeric(precision=14, scale=2),
                nullable=True,
            )
        )
        batch_op.add_column(
            sa.Column(
                "english_exam_status",
                sa.String(length=24),
                nullable=False,
                server_default="not_started",
            )
        )
        batch_op.add_column(
            sa.Column(
                "application_progress_stage",
                sa.String(length=32),
                nullable=False,
                server_default="exploring",
            )
        )
        batch_op.create_check_constraint(
            op.f("ck_student_profiles_budget_max_non_neg"),
            "approx_budget_max_amount IS NULL OR approx_budget_max_amount >= 0",
        )
        batch_op.create_check_constraint(
            op.f("ck_student_profiles_budget_range_valid"),
            "approx_budget_amount IS NULL OR approx_budget_max_amount IS NULL "
            "OR approx_budget_max_amount >= approx_budget_amount",
        )
        batch_op.create_check_constraint(
            op.f("ck_student_profiles_english_exam_status"),
            "english_exam_status IN ('not_started', 'preparing', 'booked', 'taken', 'exempt_unsure')",
        )
        batch_op.create_check_constraint(
            op.f("ck_student_profiles_application_progress_stage"),
            "application_progress_stage IN ('exploring', 'shortlisting', 'preparing_exams', "
            "'preparing_documents', 'applying', 'awaiting_decisions', 'admitted_visa_prep')",
        )


def downgrade() -> None:
    with op.batch_alter_table("student_profiles") as batch_op:
        batch_op.drop_constraint(
            op.f("ck_student_profiles_application_progress_stage"),
            type_="check",
        )
        batch_op.drop_constraint(
            op.f("ck_student_profiles_english_exam_status"),
            type_="check",
        )
        batch_op.drop_constraint(
            op.f("ck_student_profiles_budget_range_valid"),
            type_="check",
        )
        batch_op.drop_constraint(
            op.f("ck_student_profiles_budget_max_non_neg"),
            type_="check",
        )
        batch_op.drop_column("application_progress_stage")
        batch_op.drop_column("english_exam_status")
        batch_op.drop_column("approx_budget_max_amount")
        batch_op.drop_column("current_education_level")
        batch_op.drop_column("phone_number")
