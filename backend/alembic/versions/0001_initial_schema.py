"""Initial GlobalPath PostgreSQL schema (42 normalized tables).

Revision ID: 0001_initial_schema
Revises:
Create Date: 2026-12-25
"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op
from sqlalchemy.dialects import postgresql

revision: str = "0001_initial_schema"
down_revision: str | None = None
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.create_table(
        "countries",
        sa.Column("code", sa.String(length=2), nullable=False),
        sa.Column("name", sa.String(length=120), nullable=False),
        sa.Column("currency_code", sa.String(length=3), nullable=False),
        sa.Column("region", sa.String(length=80), nullable=True),
        sa.Column("is_active_mvp", sa.Boolean(), nullable=False),
        sa.Column("default_application_portal_source_id", sa.Uuid(), nullable=True),
        sa.Column("summary", sa.Text(), nullable=True),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.PrimaryKeyConstraint("code", name=op.f("pk_countries")),
        sa.CheckConstraint(
            "length(code) = 2 AND code = upper(code)", name=op.f("ck_countries_code_iso2")
        ),
        sa.CheckConstraint(
            "length(currency_code) = 3 AND currency_code = upper(currency_code)",
            name=op.f("ck_countries_currency_iso3"),
        ),
        sa.UniqueConstraint("name", name=op.f("uq_countries_name")),
    )

    op.create_table(
        "permissions",
        sa.Column("code", sa.String(length=80), nullable=False),
        sa.Column("description", sa.Text(), nullable=True),
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_permissions")),
        sa.UniqueConstraint("code", name=op.f("uq_permissions_code")),
    )

    op.create_table(
        "roles",
        sa.Column("code", sa.String(length=40), nullable=False),
        sa.Column("name", sa.String(length=80), nullable=False),
        sa.Column("description", sa.Text(), nullable=True),
        sa.Column("is_system", sa.Boolean(), nullable=False),
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_roles")),
        sa.UniqueConstraint("code", name=op.f("uq_roles_code")),
    )

    op.create_table(
        "users",
        sa.Column("email", sa.String(length=320), nullable=False),
        sa.Column("password_hash", sa.String(length=255), nullable=False),
        sa.Column("is_email_verified", sa.Boolean(), nullable=False),
        sa.Column("email_verified_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("age_confirmed_18_plus", sa.Boolean(), nullable=False),
        sa.Column("account_status", sa.String(length=32), nullable=False),
        sa.Column("deleted_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_users")),
        sa.CheckConstraint(
            "account_status IN ('active', 'suspended', 'pending_deletion', 'deleted')",
            name=op.f("ck_users_account_status"),
        ),
        sa.UniqueConstraint("email", name=op.f("uq_users_email")),
    )
    op.create_index(op.f("ix_users_account_status"), "users", ["account_status"], unique=False)

    op.create_table(
        "academic_records",
        sa.Column("user_id", sa.Uuid(), nullable=False),
        sa.Column("record_type", sa.String(length=24), nullable=False),
        sa.Column("degree_name", sa.String(length=160), nullable=False),
        sa.Column("institution_name", sa.String(length=200), nullable=True),
        sa.Column("field_of_study", sa.String(length=120), nullable=True),
        sa.Column("country_code", sa.String(length=2), nullable=True),
        sa.Column("duration_years", sa.Numeric(precision=3, scale=1), nullable=True),
        sa.Column("completion_year", sa.Integer(), nullable=True),
        sa.Column("grading_scale", sa.String(length=40), nullable=True),
        sa.Column("score_value", sa.Numeric(precision=6, scale=2), nullable=True),
        sa.Column("score_max", sa.Numeric(precision=6, scale=2), nullable=True),
        sa.Column("backlogs_count", sa.Integer(), nullable=True),
        sa.Column("is_primary", sa.Boolean(), nullable=False),
        sa.Column("is_private", sa.Boolean(), nullable=False),
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_academic_records")),
        sa.CheckConstraint(
            "backlogs_count IS NULL OR backlogs_count >= 0",
            name=op.f("ck_academic_records_backlogs_non_neg"),
        ),
        sa.CheckConstraint(
            "duration_years IS NULL OR duration_years > 0",
            name=op.f("ck_academic_records_duration_positive"),
        ),
        sa.CheckConstraint(
            "record_type IN ('secondary', 'undergraduate', 'postgraduate', 'diploma', 'other')",
            name=op.f("ck_academic_records_record_type"),
        ),
        sa.CheckConstraint(
            "score_max IS NULL OR score_max > 0",
            name=op.f("ck_academic_records_score_max_positive"),
        ),
        sa.CheckConstraint(
            "score_value IS NULL OR score_value >= 0",
            name=op.f("ck_academic_records_score_non_neg"),
        ),
        sa.ForeignKeyConstraint(
            ["country_code"],
            ["countries.code"],
            name=op.f("fk_academic_records_country_code_countries"),
            ondelete="SET NULL",
        ),
        sa.ForeignKeyConstraint(
            ["user_id"],
            ["users.id"],
            name=op.f("fk_academic_records_user_id_users"),
            ondelete="CASCADE",
        ),
    )
    op.create_index(op.f("ix_academic_records_user"), "academic_records", ["user_id"], unique=False)

    op.create_table(
        "admin_audit_logs",
        sa.Column("actor_user_id", sa.Uuid(), nullable=True),
        sa.Column("actor_role", sa.String(length=40), nullable=False),
        sa.Column("action", sa.String(length=100), nullable=False),
        sa.Column("entity_type", sa.String(length=64), nullable=False),
        sa.Column("entity_id", sa.Uuid(), nullable=True),
        sa.Column("reason", sa.Text(), nullable=True),
        sa.Column(
            "diff_summary",
            sa.JSON().with_variant(postgresql.JSONB(astext_type=sa.Text()), "postgresql"),
            nullable=True,
        ),
        sa.Column("request_id", sa.String(length=80), nullable=True),
        sa.Column("ip_hash", sa.String(length=64), nullable=True),
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_admin_audit_logs")),
        sa.ForeignKeyConstraint(
            ["actor_user_id"],
            ["users.id"],
            name=op.f("fk_admin_audit_logs_actor_user_id_users"),
            ondelete="SET NULL",
        ),
    )
    op.create_index(
        op.f("ix_admin_audit_logs_action"), "admin_audit_logs", ["action"], unique=False
    )
    op.create_index(
        op.f("ix_admin_audit_logs_actor_created"),
        "admin_audit_logs",
        ["actor_user_id", "created_at"],
        unique=False,
    )
    op.create_index(
        op.f("ix_admin_audit_logs_entity"),
        "admin_audit_logs",
        ["entity_type", "entity_id"],
        unique=False,
    )

    op.create_table(
        "auth_tokens",
        sa.Column("user_id", sa.Uuid(), nullable=False),
        sa.Column("purpose", sa.String(length=32), nullable=False),
        sa.Column("token_hash", sa.String(length=64), nullable=False),
        sa.Column("expires_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("used_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_auth_tokens")),
        sa.CheckConstraint(
            "purpose IN ('email_verification', 'password_reset')",
            name=op.f("ck_auth_tokens_purpose"),
        ),
        sa.ForeignKeyConstraint(
            ["user_id"], ["users.id"], name=op.f("fk_auth_tokens_user_id_users"), ondelete="CASCADE"
        ),
        sa.UniqueConstraint("token_hash", name=op.f("uq_auth_tokens_token_hash")),
    )
    op.create_index(
        op.f("ix_auth_tokens_user_purpose"), "auth_tokens", ["user_id", "purpose"], unique=False
    )

    op.create_table(
        "cities",
        sa.Column("country_code", sa.String(length=2), nullable=False),
        sa.Column("name", sa.String(length=120), nullable=False),
        sa.Column("state_or_province", sa.String(length=120), nullable=False),
        sa.Column("is_major_student_hub", sa.Boolean(), nullable=False),
        sa.Column("cost_tier", sa.String(length=32), nullable=True),
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_cities")),
        sa.ForeignKeyConstraint(
            ["country_code"],
            ["countries.code"],
            name=op.f("fk_cities_country_code_countries"),
            ondelete="RESTRICT",
        ),
        sa.UniqueConstraint(
            "country_code", "name", "state_or_province", name=op.f("country_name_state")
        ),
    )
    op.create_index(op.f("ix_cities_country"), "cities", ["country_code"], unique=False)

    op.create_table(
        "content_reports",
        sa.Column("reporter_id", sa.Uuid(), nullable=True),
        sa.Column("target_type", sa.String(length=32), nullable=False),
        sa.Column("target_id", sa.Uuid(), nullable=False),
        sa.Column("reason_code", sa.String(length=48), nullable=False),
        sa.Column("details", sa.Text(), nullable=True),
        sa.Column("status", sa.String(length=20), nullable=False),
        sa.Column("resolved_by_id", sa.Uuid(), nullable=True),
        sa.Column("resolution_note", sa.Text(), nullable=True),
        sa.Column("resolved_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_content_reports")),
        sa.CheckConstraint(
            "status IN ('open', 'under_review', 'resolved', 'dismissed')",
            name=op.f("ck_content_reports_status"),
        ),
        sa.CheckConstraint(
            "target_type IN ('mentor_profile', 'message', 'user', 'data_source', 'ai_response')",
            name=op.f("ck_content_reports_target_type"),
        ),
        sa.ForeignKeyConstraint(
            ["reporter_id"],
            ["users.id"],
            name=op.f("fk_content_reports_reporter_id_users"),
            ondelete="SET NULL",
        ),
        sa.ForeignKeyConstraint(
            ["resolved_by_id"],
            ["users.id"],
            name=op.f("fk_content_reports_resolved_by_id_users"),
            ondelete="SET NULL",
        ),
    )
    op.create_index(
        op.f("ix_content_reports_status_target"),
        "content_reports",
        ["status", "target_type", "created_at"],
        unique=False,
    )

    op.create_table(
        "data_sources",
        sa.Column("url", sa.String(length=2048), nullable=False),
        sa.Column("title", sa.String(length=300), nullable=False),
        sa.Column("publisher_name", sa.String(length=200), nullable=False),
        sa.Column("source_type", sa.String(length=40), nullable=False),
        sa.Column("country_code", sa.String(length=2), nullable=True),
        sa.Column("applicable_intake", sa.String(length=40), nullable=True),
        sa.Column("reliability_classification", sa.String(length=32), nullable=False),
        sa.Column("verification_status", sa.String(length=24), nullable=False),
        sa.Column("last_checked_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("next_review_due_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("reviewed_by_id", sa.Uuid(), nullable=True),
        sa.Column("notes", sa.Text(), nullable=True),
        sa.Column("is_active", sa.Boolean(), nullable=False),
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_data_sources")),
        sa.CheckConstraint(
            "reliability_classification IN ('official_source', 'verified_by_globalpath', 'estimated_cost', 'student_experience', 'unverified')",
            name=op.f("ck_data_sources_reliability_classification"),
        ),
        sa.CheckConstraint(
            "source_type IN ('government_immigration', 'government_education', 'credential_evaluation', 'university_official', 'scholarship_body', 'exam_provider', 'central_bank_fx', 'application_portal', 'internal_policy')",
            name=op.f("ck_data_sources_source_type"),
        ),
        sa.CheckConstraint(
            "verification_status IN ('draft', 'needs_review', 'verified', 'expired', 'archived')",
            name=op.f("ck_data_sources_verification_status"),
        ),
        sa.CheckConstraint(
            "verification_status <> 'verified' OR (reviewed_by_id IS NOT NULL AND last_checked_at IS NOT NULL)",
            name=op.f("ck_data_sources_verified_requires_review"),
        ),
        sa.ForeignKeyConstraint(
            ["country_code"],
            ["countries.code"],
            name=op.f("fk_data_sources_country_code_countries"),
            ondelete="SET NULL",
        ),
        sa.ForeignKeyConstraint(
            ["reviewed_by_id"],
            ["users.id"],
            name=op.f("fk_data_sources_reviewed_by_id_users"),
            ondelete="SET NULL",
        ),
        sa.UniqueConstraint("url", name=op.f("uq_data_sources_url")),
    )
    op.create_index(
        op.f("ix_data_sources_country_type"),
        "data_sources",
        ["country_code", "source_type"],
        unique=False,
    )
    op.create_index(
        op.f("ix_data_sources_status_review_due"),
        "data_sources",
        ["verification_status", "next_review_due_at"],
        unique=False,
    )

    op.create_table(
        "documents",
        sa.Column("user_id", sa.Uuid(), nullable=False),
        sa.Column("document_category", sa.String(length=40), nullable=False),
        sa.Column("original_filename", sa.String(length=255), nullable=False),
        sa.Column("storage_key", sa.String(length=255), nullable=False),
        sa.Column("mime_type", sa.String(length=120), nullable=False),
        sa.Column("file_size_bytes", sa.BigInteger(), nullable=False),
        sa.Column("sha256_checksum", sa.String(length=64), nullable=False),
        sa.Column("is_sensitive_proof", sa.Boolean(), nullable=False),
        sa.Column("scan_status", sa.String(length=20), nullable=False),
        sa.Column("deleted_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_documents")),
        sa.CheckConstraint(
            "document_category IN ('transcript', 'degree_certificate', 'sop', 'lor', 'resume_cv', 'financial_checklist', 'bank_statement_reference', 'admission_letter', 'passport_copy', 'exam_scorecard', 'mentor_verification_proof', 'other')",
            name=op.f("ck_documents_document_category"),
        ),
        sa.CheckConstraint(
            "file_size_bytes > 0 AND file_size_bytes <= 10485760",
            name=op.f("ck_documents_file_size_limit"),
        ),
        sa.CheckConstraint(
            "scan_status IN ('pending', 'clean', 'flagged', 'not_scanned')",
            name=op.f("ck_documents_scan_status"),
        ),
        sa.ForeignKeyConstraint(
            ["user_id"], ["users.id"], name=op.f("fk_documents_user_id_users"), ondelete="CASCADE"
        ),
        sa.UniqueConstraint("storage_key", name=op.f("uq_documents_storage_key")),
    )
    op.create_index(
        op.f("ix_documents_user_category"),
        "documents",
        ["user_id", "document_category"],
        unique=False,
    )

    op.create_table(
        "notifications",
        sa.Column("user_id", sa.Uuid(), nullable=False),
        sa.Column("notification_type", sa.String(length=32), nullable=False),
        sa.Column("title", sa.String(length=180), nullable=False),
        sa.Column("body", sa.Text(), nullable=False),
        sa.Column("action_url", sa.String(length=512), nullable=True),
        sa.Column("related_entity_type", sa.String(length=48), nullable=True),
        sa.Column("related_entity_id", sa.Uuid(), nullable=True),
        sa.Column("idempotency_key", sa.String(length=160), nullable=True),
        sa.Column("channel", sa.String(length=16), nullable=False),
        sa.Column("delivery_status", sa.String(length=16), nullable=False),
        sa.Column("read_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_notifications")),
        sa.CheckConstraint("channel IN ('in_app', 'email')", name=op.f("ck_notifications_channel")),
        sa.CheckConstraint(
            "delivery_status IN ('pending', 'sent', 'failed', 'skipped')",
            name=op.f("ck_notifications_delivery_status"),
        ),
        sa.CheckConstraint(
            "notification_type IN ('deadline_reminder', 'stale_source_alert', 'mentorship_request', 'mentorship_reply', 'verification_update', 'system_notice')",
            name=op.f("ck_notifications_notification_type"),
        ),
        sa.ForeignKeyConstraint(
            ["user_id"],
            ["users.id"],
            name=op.f("fk_notifications_user_id_users"),
            ondelete="CASCADE",
        ),
        sa.UniqueConstraint("idempotency_key", name=op.f("uq_notifications_idempotency_key")),
    )
    op.create_index(
        op.f("ix_notifications_user_read_created"),
        "notifications",
        ["user_id", "read_at", "created_at"],
        unique=False,
    )

    op.create_table(
        "role_permissions",
        sa.Column("role_id", sa.Uuid(), nullable=False),
        sa.Column("permission_id", sa.Uuid(), nullable=False),
        sa.PrimaryKeyConstraint("role_id", "permission_id", name=op.f("pk_role_permissions")),
        sa.ForeignKeyConstraint(
            ["permission_id"],
            ["permissions.id"],
            name=op.f("fk_role_permissions_permission_id_permissions"),
            ondelete="CASCADE",
        ),
        sa.ForeignKeyConstraint(
            ["role_id"],
            ["roles.id"],
            name=op.f("fk_role_permissions_role_id_roles"),
            ondelete="CASCADE",
        ),
    )

    op.create_table(
        "saved_items",
        sa.Column("user_id", sa.Uuid(), nullable=False),
        sa.Column("entity_type", sa.String(length=24), nullable=False),
        sa.Column("entity_id", sa.Uuid(), nullable=False),
        sa.Column("notes", sa.Text(), nullable=True),
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_saved_items")),
        sa.CheckConstraint(
            "entity_type IN ('university', 'course', 'scholarship', 'exam')",
            name=op.f("ck_saved_items_entity_type"),
        ),
        sa.ForeignKeyConstraint(
            ["user_id"], ["users.id"], name=op.f("fk_saved_items_user_id_users"), ondelete="CASCADE"
        ),
        sa.UniqueConstraint("user_id", "entity_type", "entity_id", name=op.f("user_entity")),
    )
    op.create_index(
        op.f("ix_saved_items_user_type"), "saved_items", ["user_id", "entity_type"], unique=False
    )

    op.create_table(
        "student_preferred_countries",
        sa.Column("user_id", sa.Uuid(), nullable=False),
        sa.Column("country_code", sa.String(length=2), nullable=False),
        sa.Column("priority_rank", sa.Integer(), nullable=False),
        sa.PrimaryKeyConstraint(
            "user_id", "country_code", name=op.f("pk_student_preferred_countries")
        ),
        sa.CheckConstraint(
            "priority_rank >= 1", name=op.f("ck_student_preferred_countries_rank_positive")
        ),
        sa.ForeignKeyConstraint(
            ["country_code"],
            ["countries.code"],
            name=op.f("fk_student_preferred_countries_country_code_countries"),
            ondelete="RESTRICT",
        ),
        sa.ForeignKeyConstraint(
            ["user_id"],
            ["users.id"],
            name=op.f("fk_student_preferred_countries_user_id_users"),
            ondelete="CASCADE",
        ),
    )

    op.create_table(
        "student_profiles",
        sa.Column("user_id", sa.Uuid(), nullable=False),
        sa.Column("display_name", sa.String(length=120), nullable=True),
        sa.Column("preferred_currency", sa.String(length=3), nullable=False),
        sa.Column("home_country_code", sa.String(length=2), nullable=True),
        sa.Column("intended_degree_level", sa.String(length=32), nullable=True),
        sa.Column("intended_subject", sa.String(length=120), nullable=True),
        sa.Column("target_intake_term", sa.String(length=24), nullable=True),
        sa.Column("target_intake_year", sa.Integer(), nullable=True),
        sa.Column("approx_budget_amount", sa.Numeric(precision=14, scale=2), nullable=True),
        sa.Column("approx_budget_currency", sa.String(length=3), nullable=True),
        sa.Column(
            "privacy_settings",
            sa.JSON().with_variant(postgresql.JSONB(astext_type=sa.Text()), "postgresql"),
            nullable=False,
        ),
        sa.Column(
            "notification_preferences",
            sa.JSON().with_variant(postgresql.JSONB(astext_type=sa.Text()), "postgresql"),
            nullable=False,
        ),
        sa.Column("onboarding_completed_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.PrimaryKeyConstraint("user_id", name=op.f("pk_student_profiles")),
        sa.CheckConstraint(
            "approx_budget_amount IS NULL OR approx_budget_amount >= 0",
            name=op.f("ck_student_profiles_budget_non_neg"),
        ),
        sa.CheckConstraint(
            "target_intake_year IS NULL OR target_intake_year BETWEEN 2024 AND 2100",
            name=op.f("ck_student_profiles_intake_year_range"),
        ),
        sa.ForeignKeyConstraint(
            ["home_country_code"],
            ["countries.code"],
            name=op.f("fk_student_profiles_home_country_code_countries"),
            ondelete="SET NULL",
        ),
        sa.ForeignKeyConstraint(
            ["user_id"],
            ["users.id"],
            name=op.f("fk_student_profiles_user_id_users"),
            ondelete="CASCADE",
        ),
    )

    op.create_table(
        "user_blocks",
        sa.Column("blocker_id", sa.Uuid(), nullable=False),
        sa.Column("blocked_id", sa.Uuid(), nullable=False),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.PrimaryKeyConstraint("blocker_id", "blocked_id", name=op.f("pk_user_blocks")),
        sa.CheckConstraint("blocker_id <> blocked_id", name=op.f("ck_user_blocks_not_self")),
        sa.ForeignKeyConstraint(
            ["blocked_id"],
            ["users.id"],
            name=op.f("fk_user_blocks_blocked_id_users"),
            ondelete="CASCADE",
        ),
        sa.ForeignKeyConstraint(
            ["blocker_id"],
            ["users.id"],
            name=op.f("fk_user_blocks_blocker_id_users"),
            ondelete="CASCADE",
        ),
    )

    op.create_table(
        "user_roles",
        sa.Column("user_id", sa.Uuid(), nullable=False),
        sa.Column("role_id", sa.Uuid(), nullable=False),
        sa.Column("assigned_by_id", sa.Uuid(), nullable=True),
        sa.Column(
            "assigned_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.PrimaryKeyConstraint("user_id", "role_id", name=op.f("pk_user_roles")),
        sa.ForeignKeyConstraint(
            ["assigned_by_id"],
            ["users.id"],
            name=op.f("fk_user_roles_assigned_by_id_users"),
            ondelete="SET NULL",
        ),
        sa.ForeignKeyConstraint(
            ["role_id"], ["roles.id"], name=op.f("fk_user_roles_role_id_roles"), ondelete="RESTRICT"
        ),
        sa.ForeignKeyConstraint(
            ["user_id"], ["users.id"], name=op.f("fk_user_roles_user_id_users"), ondelete="CASCADE"
        ),
    )

    op.create_table(
        "user_sessions",
        sa.Column("user_id", sa.Uuid(), nullable=False),
        sa.Column("token_hash", sa.String(length=64), nullable=False),
        sa.Column("csrf_token_hash", sa.String(length=64), nullable=True),
        sa.Column("user_agent_summary", sa.String(length=255), nullable=True),
        sa.Column("expires_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("revoked_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("last_used_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_user_sessions")),
        sa.ForeignKeyConstraint(
            ["user_id"],
            ["users.id"],
            name=op.f("fk_user_sessions_user_id_users"),
            ondelete="CASCADE",
        ),
        sa.UniqueConstraint("token_hash", name=op.f("uq_user_sessions_token_hash")),
    )
    op.create_index(
        op.f("ix_user_sessions_user_expires"),
        "user_sessions",
        ["user_id", "expires_at"],
        unique=False,
    )

    op.create_table(
        "exams",
        sa.Column("code", sa.String(length=40), nullable=False),
        sa.Column("name", sa.String(length=120), nullable=False),
        sa.Column("exam_type", sa.String(length=32), nullable=False),
        sa.Column("provider_name", sa.String(length=160), nullable=False),
        sa.Column("official_url", sa.String(length=2048), nullable=False),
        sa.Column("scoring_scale", sa.String(length=120), nullable=True),
        sa.Column(
            "sections_schema",
            sa.JSON().with_variant(postgresql.JSONB(astext_type=sa.Text()), "postgresql"),
            nullable=True,
        ),
        sa.Column("validity_months", sa.Integer(), nullable=True),
        sa.Column("official_fee_amount", sa.Numeric(precision=10, scale=2), nullable=True),
        sa.Column("official_fee_currency", sa.String(length=3), nullable=True),
        sa.Column("source_id", sa.Uuid(), nullable=True),
        sa.Column("verification_status", sa.String(length=24), nullable=False),
        sa.Column("last_checked_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("next_review_due_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("is_published", sa.Boolean(), nullable=False),
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_exams")),
        sa.CheckConstraint(
            "exam_type IN ('english_proficiency', 'graduate_admission', 'undergraduate_admission', 'other')",
            name=op.f("ck_exams_exam_type"),
        ),
        sa.CheckConstraint(
            "official_fee_amount IS NULL OR official_fee_amount >= 0",
            name=op.f("ck_exams_fee_non_neg"),
        ),
        sa.CheckConstraint(
            "validity_months IS NULL OR validity_months > 0",
            name=op.f("ck_exams_validity_positive"),
        ),
        sa.CheckConstraint(
            "verification_status IN ('draft', 'needs_review', 'verified', 'expired', 'archived')",
            name=op.f("ck_exams_verification_status"),
        ),
        sa.ForeignKeyConstraint(
            ["source_id"],
            ["data_sources.id"],
            name=op.f("fk_exams_source_id_data_sources"),
            ondelete="SET NULL",
        ),
        sa.UniqueConstraint("code", name=op.f("uq_exams_code")),
    )

    op.create_table(
        "fx_rates",
        sa.Column("base_currency", sa.String(length=3), nullable=False),
        sa.Column("quote_currency", sa.String(length=3), nullable=False),
        sa.Column("rate", sa.Numeric(precision=18, scale=8), nullable=False),
        sa.Column("rate_date", sa.Date(), nullable=False),
        sa.Column("source_id", sa.Uuid(), nullable=True),
        sa.Column(
            "fetched_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_fx_rates")),
        sa.CheckConstraint(
            "base_currency <> quote_currency", name=op.f("ck_fx_rates_distinct_currencies")
        ),
        sa.CheckConstraint("rate > 0", name=op.f("ck_fx_rates_rate_positive")),
        sa.ForeignKeyConstraint(
            ["source_id"],
            ["data_sources.id"],
            name=op.f("fk_fx_rates_source_id_data_sources"),
            ondelete="SET NULL",
        ),
        sa.UniqueConstraint(
            "base_currency",
            "quote_currency",
            "rate_date",
            "source_id",
            name=op.f("pair_date_source"),
        ),
    )
    op.create_index(
        op.f("ix_fx_rates_pair_date"),
        "fx_rates",
        ["base_currency", "quote_currency", "rate_date"],
        unique=False,
    )

    op.create_table(
        "proof_of_funds_rules",
        sa.Column("country_code", sa.String(length=2), nullable=False),
        sa.Column("region_or_tier", sa.String(length=80), nullable=False),
        sa.Column("amount", sa.Numeric(precision=14, scale=2), nullable=True),
        sa.Column("currency_code", sa.String(length=3), nullable=False),
        sa.Column("period", sa.String(length=24), nullable=False),
        sa.Column("max_months", sa.Integer(), nullable=True),
        sa.Column("holding_period_days", sa.Integer(), nullable=True),
        sa.Column("document_requirements_summary", sa.Text(), nullable=True),
        sa.Column("applicable_intake", sa.String(length=60), nullable=True),
        sa.Column("source_id", sa.Uuid(), nullable=True),
        sa.Column("verification_status", sa.String(length=24), nullable=False),
        sa.Column("last_checked_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("next_review_due_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_proof_of_funds_rules")),
        sa.CheckConstraint(
            "amount IS NULL OR amount >= 0", name=op.f("ck_proof_of_funds_rules_amount_non_neg")
        ),
        sa.CheckConstraint(
            "holding_period_days IS NULL OR holding_period_days >= 0",
            name=op.f("ck_proof_of_funds_rules_holding_days_non_neg"),
        ),
        sa.CheckConstraint(
            "max_months IS NULL OR max_months > 0",
            name=op.f("ck_proof_of_funds_rules_max_months_positive"),
        ),
        sa.CheckConstraint(
            "period IN ('per_year', 'per_month', 'one_time', 'university_i20_based')",
            name=op.f("ck_proof_of_funds_rules_period"),
        ),
        sa.CheckConstraint(
            "verification_status IN ('draft', 'needs_review', 'verified', 'expired', 'archived')",
            name=op.f("ck_proof_of_funds_rules_verification_status"),
        ),
        sa.ForeignKeyConstraint(
            ["country_code"],
            ["countries.code"],
            name=op.f("fk_proof_of_funds_rules_country_code_countries"),
            ondelete="RESTRICT",
        ),
        sa.ForeignKeyConstraint(
            ["source_id"],
            ["data_sources.id"],
            name=op.f("fk_proof_of_funds_rules_source_id_data_sources"),
            ondelete="SET NULL",
        ),
    )
    op.create_index(
        op.f("ix_proof_of_funds_rules_country_status"),
        "proof_of_funds_rules",
        ["country_code", "verification_status"],
        unique=False,
    )

    op.create_table(
        "universities",
        sa.Column("slug", sa.String(length=160), nullable=False),
        sa.Column("name", sa.String(length=240), nullable=False),
        sa.Column("country_code", sa.String(length=2), nullable=False),
        sa.Column("city_id", sa.Uuid(), nullable=True),
        sa.Column("institution_type", sa.String(length=32), nullable=False),
        sa.Column("official_website_url", sa.String(length=2048), nullable=True),
        sa.Column("primary_source_id", sa.Uuid(), nullable=True),
        sa.Column("reliability_label", sa.String(length=32), nullable=False),
        sa.Column("verification_status", sa.String(length=24), nullable=False),
        sa.Column("last_checked_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("next_review_due_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("description", sa.Text(), nullable=True),
        sa.Column("is_published", sa.Boolean(), nullable=False),
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_universities")),
        sa.CheckConstraint(
            "institution_type IN ('public', 'private', 'research', 'applied_sciences', 'other')",
            name=op.f("ck_universities_institution_type"),
        ),
        sa.CheckConstraint(
            "reliability_label IN ('official_source', 'verified_by_globalpath', 'estimated_cost', 'student_experience', 'unverified')",
            name=op.f("ck_universities_reliability_label"),
        ),
        sa.CheckConstraint(
            "verification_status IN ('draft', 'needs_review', 'verified', 'expired', 'archived')",
            name=op.f("ck_universities_verification_status"),
        ),
        sa.ForeignKeyConstraint(
            ["city_id"],
            ["cities.id"],
            name=op.f("fk_universities_city_id_cities"),
            ondelete="SET NULL",
        ),
        sa.ForeignKeyConstraint(
            ["country_code"],
            ["countries.code"],
            name=op.f("fk_universities_country_code_countries"),
            ondelete="RESTRICT",
        ),
        sa.ForeignKeyConstraint(
            ["primary_source_id"],
            ["data_sources.id"],
            name=op.f("fk_universities_primary_source_id_data_sources"),
            ondelete="SET NULL",
        ),
        sa.UniqueConstraint("slug", name=op.f("uq_universities_slug")),
    )
    op.create_index(
        op.f("ix_universities_country_published"),
        "universities",
        ["country_code", "is_published"],
        unique=False,
    )

    op.create_table(
        "verification_history",
        sa.Column("entity_type", sa.String(length=64), nullable=False),
        sa.Column("entity_id", sa.Uuid(), nullable=False),
        sa.Column("source_id", sa.Uuid(), nullable=True),
        sa.Column("previous_status", sa.String(length=24), nullable=True),
        sa.Column("new_status", sa.String(length=24), nullable=False),
        sa.Column("reliability_label", sa.String(length=32), nullable=False),
        sa.Column("reviewed_by_id", sa.Uuid(), nullable=True),
        sa.Column("reason", sa.Text(), nullable=True),
        sa.Column(
            "snapshot_meta",
            sa.JSON().with_variant(postgresql.JSONB(astext_type=sa.Text()), "postgresql"),
            nullable=True,
        ),
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_verification_history")),
        sa.CheckConstraint(
            "new_status IN ('draft', 'needs_review', 'verified', 'expired', 'archived')",
            name=op.f("ck_verification_history_new_status"),
        ),
        sa.CheckConstraint(
            "reliability_label IN ('official_source', 'verified_by_globalpath', 'estimated_cost', 'student_experience', 'unverified')",
            name=op.f("ck_verification_history_reliability_label"),
        ),
        sa.ForeignKeyConstraint(
            ["reviewed_by_id"],
            ["users.id"],
            name=op.f("fk_verification_history_reviewed_by_id_users"),
            ondelete="SET NULL",
        ),
        sa.ForeignKeyConstraint(
            ["source_id"],
            ["data_sources.id"],
            name=op.f("fk_verification_history_source_id_data_sources"),
            ondelete="SET NULL",
        ),
    )
    op.create_index(
        op.f("ix_verification_history_entity_created"),
        "verification_history",
        ["entity_type", "entity_id", "created_at"],
        unique=False,
    )

    op.create_table(
        "courses",
        sa.Column("university_id", sa.Uuid(), nullable=False),
        sa.Column("slug", sa.String(length=160), nullable=False),
        sa.Column("title", sa.String(length=240), nullable=False),
        sa.Column("degree_level", sa.String(length=24), nullable=False),
        sa.Column("subject_area", sa.String(length=120), nullable=False),
        sa.Column("duration_months", sa.Integer(), nullable=True),
        sa.Column("language_of_instruction", sa.String(length=80), nullable=True),
        sa.Column("tuition_amount", sa.Numeric(precision=14, scale=2), nullable=True),
        sa.Column("tuition_currency", sa.String(length=3), nullable=True),
        sa.Column("tuition_period", sa.String(length=24), nullable=True),
        sa.Column("tuition_label", sa.String(length=32), nullable=False),
        sa.Column("entry_requirements_summary", sa.Text(), nullable=True),
        sa.Column("accepts_three_year_degree", sa.Boolean(), nullable=True),
        sa.Column("min_gpa_note", sa.String(length=200), nullable=True),
        sa.Column("official_course_url", sa.String(length=2048), nullable=True),
        sa.Column("source_id", sa.Uuid(), nullable=True),
        sa.Column("verification_status", sa.String(length=24), nullable=False),
        sa.Column("last_checked_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("next_review_due_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("is_published", sa.Boolean(), nullable=False),
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_courses")),
        sa.CheckConstraint(
            "degree_level IN ('bachelors', 'masters', 'phd', 'diploma', 'certificate')",
            name=op.f("ck_courses_degree_level"),
        ),
        sa.CheckConstraint(
            "duration_months IS NULL OR duration_months > 0",
            name=op.f("ck_courses_duration_positive"),
        ),
        sa.CheckConstraint(
            "tuition_label IN ('official_source', 'verified_by_globalpath', 'estimated_cost', 'student_experience', 'unverified')",
            name=op.f("ck_courses_tuition_label"),
        ),
        sa.CheckConstraint(
            "tuition_amount IS NULL OR tuition_amount >= 0", name=op.f("ck_courses_tuition_non_neg")
        ),
        sa.CheckConstraint(
            "tuition_period IS NULL OR tuition_period IN ('per_year', 'per_semester', 'total_program', 'per_credit')",
            name=op.f("ck_courses_tuition_period"),
        ),
        sa.CheckConstraint(
            "verification_status IN ('draft', 'needs_review', 'verified', 'expired', 'archived')",
            name=op.f("ck_courses_verification_status"),
        ),
        sa.ForeignKeyConstraint(
            ["source_id"],
            ["data_sources.id"],
            name=op.f("fk_courses_source_id_data_sources"),
            ondelete="SET NULL",
        ),
        sa.ForeignKeyConstraint(
            ["university_id"],
            ["universities.id"],
            name=op.f("fk_courses_university_id_universities"),
            ondelete="CASCADE",
        ),
        sa.UniqueConstraint("university_id", "slug", name=op.f("university_slug")),
    )
    op.create_index(
        op.f("ix_courses_degree_subject"), "courses", ["degree_level", "subject_area"], unique=False
    )
    op.create_index(
        op.f("ix_courses_university_published"),
        "courses",
        ["university_id", "is_published"],
        unique=False,
    )

    op.create_table(
        "mentor_profiles",
        sa.Column("user_id", sa.Uuid(), nullable=False),
        sa.Column("headline", sa.String(length=180), nullable=False),
        sa.Column("bio", sa.Text(), nullable=True),
        sa.Column("country_code", sa.String(length=2), nullable=False),
        sa.Column("university_id", sa.Uuid(), nullable=True),
        sa.Column("program_name", sa.String(length=160), nullable=True),
        sa.Column("intake_year", sa.Integer(), nullable=True),
        sa.Column(
            "languages_spoken",
            sa.JSON().with_variant(postgresql.JSONB(astext_type=sa.Text()), "postgresql"),
            nullable=True,
        ),
        sa.Column("is_accepting_requests", sa.Boolean(), nullable=False),
        sa.Column("verification_status", sa.String(length=20), nullable=False),
        sa.Column("verification_proof_document_id", sa.Uuid(), nullable=True),
        sa.Column("verified_by_id", sa.Uuid(), nullable=True),
        sa.Column("verified_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("verification_note", sa.Text(), nullable=True),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.PrimaryKeyConstraint("user_id", name=op.f("pk_mentor_profiles")),
        sa.CheckConstraint(
            "verification_status IN ('unverified', 'pending', 'verified', 'rejected', 'revoked')",
            name=op.f("ck_mentor_profiles_verification_status"),
        ),
        sa.CheckConstraint(
            "verification_status <> 'verified' OR (verified_by_id IS NOT NULL AND verified_at IS NOT NULL)",
            name=op.f("ck_mentor_profiles_verified_requires_reviewer"),
        ),
        sa.ForeignKeyConstraint(
            ["country_code"],
            ["countries.code"],
            name=op.f("fk_mentor_profiles_country_code_countries"),
            ondelete="RESTRICT",
        ),
        sa.ForeignKeyConstraint(
            ["university_id"],
            ["universities.id"],
            name=op.f("fk_mentor_profiles_university_id_universities"),
            ondelete="SET NULL",
        ),
        sa.ForeignKeyConstraint(
            ["user_id"],
            ["users.id"],
            name=op.f("fk_mentor_profiles_user_id_users"),
            ondelete="CASCADE",
        ),
        sa.ForeignKeyConstraint(
            ["verification_proof_document_id"],
            ["documents.id"],
            name=op.f("fk_mentor_profiles_verification_proof_document_id_documents"),
            ondelete="SET NULL",
        ),
        sa.ForeignKeyConstraint(
            ["verified_by_id"],
            ["users.id"],
            name=op.f("fk_mentor_profiles_verified_by_id_users"),
            ondelete="SET NULL",
        ),
    )
    op.create_index(
        op.f("ix_mentor_profiles_country_status"),
        "mentor_profiles",
        ["country_code", "verification_status", "is_accepting_requests"],
        unique=False,
    )

    op.create_table(
        "scholarships",
        sa.Column("slug", sa.String(length=160), nullable=False),
        sa.Column("title", sa.String(length=240), nullable=False),
        sa.Column("provider_name", sa.String(length=200), nullable=False),
        sa.Column("country_code", sa.String(length=2), nullable=True),
        sa.Column("university_id", sa.Uuid(), nullable=True),
        sa.Column("funding_type", sa.String(length=24), nullable=False),
        sa.Column("award_amount", sa.Numeric(precision=14, scale=2), nullable=True),
        sa.Column("award_currency", sa.String(length=3), nullable=True),
        sa.Column("award_description", sa.Text(), nullable=True),
        sa.Column("application_deadline_date", sa.Date(), nullable=True),
        sa.Column("applicable_intake", sa.String(length=60), nullable=True),
        sa.Column("official_url", sa.String(length=2048), nullable=True),
        sa.Column("source_id", sa.Uuid(), nullable=True),
        sa.Column("reliability_label", sa.String(length=32), nullable=False),
        sa.Column("verification_status", sa.String(length=24), nullable=False),
        sa.Column("last_checked_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("next_review_due_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("is_published", sa.Boolean(), nullable=False),
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_scholarships")),
        sa.CheckConstraint(
            "award_amount IS NULL OR award_amount >= 0", name=op.f("ck_scholarships_award_non_neg")
        ),
        sa.CheckConstraint(
            "funding_type IN ('full', 'partial', 'tuition_only', 'stipend', 'fee_waiver', 'other')",
            name=op.f("ck_scholarships_funding_type"),
        ),
        sa.CheckConstraint(
            "reliability_label IN ('official_source', 'verified_by_globalpath', 'estimated_cost', 'student_experience', 'unverified')",
            name=op.f("ck_scholarships_reliability_label"),
        ),
        sa.CheckConstraint(
            "verification_status IN ('draft', 'needs_review', 'verified', 'expired', 'archived')",
            name=op.f("ck_scholarships_verification_status"),
        ),
        sa.ForeignKeyConstraint(
            ["country_code"],
            ["countries.code"],
            name=op.f("fk_scholarships_country_code_countries"),
            ondelete="SET NULL",
        ),
        sa.ForeignKeyConstraint(
            ["source_id"],
            ["data_sources.id"],
            name=op.f("fk_scholarships_source_id_data_sources"),
            ondelete="SET NULL",
        ),
        sa.ForeignKeyConstraint(
            ["university_id"],
            ["universities.id"],
            name=op.f("fk_scholarships_university_id_universities"),
            ondelete="SET NULL",
        ),
        sa.UniqueConstraint("slug", name=op.f("uq_scholarships_slug")),
    )
    op.create_index(
        op.f("ix_scholarships_country_funding"),
        "scholarships",
        ["country_code", "funding_type", "is_published"],
        unique=False,
    )
    op.create_index(
        op.f("ix_scholarships_deadline"),
        "scholarships",
        ["application_deadline_date"],
        unique=False,
    )

    op.create_table(
        "student_exam_records",
        sa.Column("user_id", sa.Uuid(), nullable=False),
        sa.Column("exam_id", sa.Uuid(), nullable=False),
        sa.Column("status", sa.String(length=24), nullable=False),
        sa.Column("planned_or_taken_date", sa.Date(), nullable=True),
        sa.Column("overall_score", sa.Numeric(precision=6, scale=2), nullable=True),
        sa.Column(
            "section_scores",
            sa.JSON().with_variant(postgresql.JSONB(astext_type=sa.Text()), "postgresql"),
            nullable=True,
        ),
        sa.Column("notes", sa.Text(), nullable=True),
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_student_exam_records")),
        sa.CheckConstraint(
            "overall_score IS NULL OR overall_score >= 0",
            name=op.f("ck_student_exam_records_overall_score_non_neg"),
        ),
        sa.CheckConstraint(
            "status IN ('not_started', 'planned', 'taken', 'expired')",
            name=op.f("ck_student_exam_records_status"),
        ),
        sa.ForeignKeyConstraint(
            ["exam_id"],
            ["exams.id"],
            name=op.f("fk_student_exam_records_exam_id_exams"),
            ondelete="RESTRICT",
        ),
        sa.ForeignKeyConstraint(
            ["user_id"],
            ["users.id"],
            name=op.f("fk_student_exam_records_user_id_users"),
            ondelete="CASCADE",
        ),
    )
    op.create_index(
        op.f("ix_student_exam_records_user_exam"),
        "student_exam_records",
        ["user_id", "exam_id"],
        unique=False,
    )

    op.create_table(
        "visa_requirements",
        sa.Column("country_code", sa.String(length=2), nullable=False),
        sa.Column("visa_name", sa.String(length=160), nullable=False),
        sa.Column("visa_category_code", sa.String(length=40), nullable=True),
        sa.Column("summary", sa.Text(), nullable=True),
        sa.Column("processing_time_note", sa.String(length=200), nullable=True),
        sa.Column("work_rights_summary", sa.Text(), nullable=True),
        sa.Column("official_portal_url", sa.String(length=2048), nullable=False),
        sa.Column("source_id", sa.Uuid(), nullable=True),
        sa.Column("proof_of_funds_rule_id", sa.Uuid(), nullable=True),
        sa.Column("verification_status", sa.String(length=24), nullable=False),
        sa.Column("last_checked_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("next_review_due_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("is_published", sa.Boolean(), nullable=False),
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_visa_requirements")),
        sa.CheckConstraint(
            "verification_status IN ('draft', 'needs_review', 'verified', 'expired', 'archived')",
            name=op.f("ck_visa_requirements_verification_status"),
        ),
        sa.ForeignKeyConstraint(
            ["country_code"],
            ["countries.code"],
            name=op.f("fk_visa_requirements_country_code_countries"),
            ondelete="RESTRICT",
        ),
        sa.ForeignKeyConstraint(
            ["proof_of_funds_rule_id"],
            ["proof_of_funds_rules.id"],
            name=op.f("fk_visa_requirements_proof_of_funds_rule_id_proof_of_funds_rules"),
            ondelete="SET NULL",
        ),
        sa.ForeignKeyConstraint(
            ["source_id"],
            ["data_sources.id"],
            name=op.f("fk_visa_requirements_source_id_data_sources"),
            ondelete="SET NULL",
        ),
    )
    op.create_index(
        op.f("ix_visa_requirements_country_published"),
        "visa_requirements",
        ["country_code", "is_published"],
        unique=False,
    )

    op.create_table(
        "exam_requirements",
        sa.Column("exam_id", sa.Uuid(), nullable=False),
        sa.Column("scope_type", sa.String(length=24), nullable=False),
        sa.Column("course_id", sa.Uuid(), nullable=True),
        sa.Column("university_id", sa.Uuid(), nullable=True),
        sa.Column("country_code", sa.String(length=2), nullable=True),
        sa.Column("scholarship_id", sa.Uuid(), nullable=True),
        sa.Column("is_accepted", sa.Boolean(), nullable=False),
        sa.Column("is_mandatory", sa.Boolean(), nullable=False),
        sa.Column("min_overall_score", sa.Numeric(precision=6, scale=2), nullable=True),
        sa.Column(
            "min_section_scores",
            sa.JSON().with_variant(postgresql.JSONB(astext_type=sa.Text()), "postgresql"),
            nullable=True,
        ),
        sa.Column("notes", sa.Text(), nullable=True),
        sa.Column("source_id", sa.Uuid(), nullable=True),
        sa.Column("verification_status", sa.String(length=24), nullable=False),
        sa.Column("last_checked_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_exam_requirements")),
        sa.CheckConstraint(
            "(scope_type = 'course' AND course_id IS NOT NULL AND university_id IS NULL AND country_code IS NULL AND scholarship_id IS NULL) OR (scope_type = 'university' AND university_id IS NOT NULL AND course_id IS NULL AND country_code IS NULL AND scholarship_id IS NULL) OR (scope_type = 'country_visa' AND country_code IS NOT NULL AND course_id IS NULL AND university_id IS NULL AND scholarship_id IS NULL) OR (scope_type = 'scholarship' AND scholarship_id IS NOT NULL AND course_id IS NULL AND university_id IS NULL AND country_code IS NULL)",
            name=op.f("ck_exam_requirements_exactly_one_target_matches_scope"),
        ),
        sa.CheckConstraint(
            "min_overall_score IS NULL OR min_overall_score >= 0",
            name=op.f("ck_exam_requirements_min_score_non_neg"),
        ),
        sa.CheckConstraint(
            "scope_type IN ('course', 'university', 'country_visa', 'scholarship')",
            name=op.f("ck_exam_requirements_scope_type"),
        ),
        sa.CheckConstraint(
            "verification_status IN ('draft', 'needs_review', 'verified', 'expired', 'archived')",
            name=op.f("ck_exam_requirements_verification_status"),
        ),
        sa.ForeignKeyConstraint(
            ["country_code"],
            ["countries.code"],
            name=op.f("fk_exam_requirements_country_code_countries"),
            ondelete="CASCADE",
        ),
        sa.ForeignKeyConstraint(
            ["course_id"],
            ["courses.id"],
            name=op.f("fk_exam_requirements_course_id_courses"),
            ondelete="CASCADE",
        ),
        sa.ForeignKeyConstraint(
            ["exam_id"],
            ["exams.id"],
            name=op.f("fk_exam_requirements_exam_id_exams"),
            ondelete="RESTRICT",
        ),
        sa.ForeignKeyConstraint(
            ["scholarship_id"],
            ["scholarships.id"],
            name=op.f("fk_exam_requirements_scholarship_id_scholarships"),
            ondelete="CASCADE",
        ),
        sa.ForeignKeyConstraint(
            ["source_id"],
            ["data_sources.id"],
            name=op.f("fk_exam_requirements_source_id_data_sources"),
            ondelete="SET NULL",
        ),
        sa.ForeignKeyConstraint(
            ["university_id"],
            ["universities.id"],
            name=op.f("fk_exam_requirements_university_id_universities"),
            ondelete="CASCADE",
        ),
    )
    op.create_index(
        op.f("ix_exam_requirements_exam_scope"),
        "exam_requirements",
        ["exam_id", "scope_type"],
        unique=False,
    )

    op.create_table(
        "financial_plans",
        sa.Column("user_id", sa.Uuid(), nullable=False),
        sa.Column("name", sa.String(length=160), nullable=False),
        sa.Column("country_code", sa.String(length=2), nullable=False),
        sa.Column("university_id", sa.Uuid(), nullable=True),
        sa.Column("course_id", sa.Uuid(), nullable=True),
        sa.Column("proof_of_funds_rule_id", sa.Uuid(), nullable=True),
        sa.Column("plan_currency", sa.String(length=3), nullable=False),
        sa.Column("program_duration_months", sa.Integer(), nullable=False),
        sa.Column("available_savings_amount", sa.Numeric(precision=14, scale=2), nullable=False),
        sa.Column("available_savings_currency", sa.String(length=3), nullable=False),
        sa.Column("planned_loan_amount", sa.Numeric(precision=14, scale=2), nullable=False),
        sa.Column("planned_loan_currency", sa.String(length=3), nullable=False),
        sa.Column("notes", sa.Text(), nullable=True),
        sa.Column("is_archived", sa.Boolean(), nullable=False),
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_financial_plans")),
        sa.CheckConstraint(
            "program_duration_months > 0", name=op.f("ck_financial_plans_duration_positive")
        ),
        sa.CheckConstraint(
            "planned_loan_amount >= 0", name=op.f("ck_financial_plans_loan_non_neg")
        ),
        sa.CheckConstraint(
            "available_savings_amount >= 0", name=op.f("ck_financial_plans_savings_non_neg")
        ),
        sa.ForeignKeyConstraint(
            ["country_code"],
            ["countries.code"],
            name=op.f("fk_financial_plans_country_code_countries"),
            ondelete="RESTRICT",
        ),
        sa.ForeignKeyConstraint(
            ["course_id"],
            ["courses.id"],
            name=op.f("fk_financial_plans_course_id_courses"),
            ondelete="SET NULL",
        ),
        sa.ForeignKeyConstraint(
            ["proof_of_funds_rule_id"],
            ["proof_of_funds_rules.id"],
            name=op.f("fk_financial_plans_proof_of_funds_rule_id_proof_of_funds_rules"),
            ondelete="SET NULL",
        ),
        sa.ForeignKeyConstraint(
            ["university_id"],
            ["universities.id"],
            name=op.f("fk_financial_plans_university_id_universities"),
            ondelete="SET NULL",
        ),
        sa.ForeignKeyConstraint(
            ["user_id"],
            ["users.id"],
            name=op.f("fk_financial_plans_user_id_users"),
            ondelete="CASCADE",
        ),
    )
    op.create_index(
        op.f("ix_financial_plans_user_archived"),
        "financial_plans",
        ["user_id", "is_archived"],
        unique=False,
    )

    op.create_table(
        "intakes",
        sa.Column("course_id", sa.Uuid(), nullable=False),
        sa.Column("intake_term", sa.String(length=24), nullable=False),
        sa.Column("intake_year", sa.Integer(), nullable=False),
        sa.Column("application_open_date", sa.Date(), nullable=True),
        sa.Column("application_deadline_date", sa.Date(), nullable=True),
        sa.Column("deadline_type", sa.String(length=24), nullable=False),
        sa.Column("source_id", sa.Uuid(), nullable=True),
        sa.Column("verification_status", sa.String(length=24), nullable=False),
        sa.Column("last_checked_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_intakes")),
        sa.CheckConstraint(
            "deadline_type IN ('priority', 'regular', 'international', 'rolling', 'final')",
            name=op.f("ck_intakes_deadline_type"),
        ),
        sa.CheckConstraint(
            "intake_term IN ('fall', 'winter', 'spring', 'summer', 'rolling', 'other')",
            name=op.f("ck_intakes_intake_term"),
        ),
        sa.CheckConstraint(
            "intake_year BETWEEN 2024 AND 2100", name=op.f("ck_intakes_intake_year_range")
        ),
        sa.CheckConstraint(
            "verification_status IN ('draft', 'needs_review', 'verified', 'expired', 'archived')",
            name=op.f("ck_intakes_verification_status"),
        ),
        sa.ForeignKeyConstraint(
            ["course_id"],
            ["courses.id"],
            name=op.f("fk_intakes_course_id_courses"),
            ondelete="CASCADE",
        ),
        sa.ForeignKeyConstraint(
            ["source_id"],
            ["data_sources.id"],
            name=op.f("fk_intakes_source_id_data_sources"),
            ondelete="SET NULL",
        ),
        sa.UniqueConstraint(
            "course_id",
            "intake_term",
            "intake_year",
            "deadline_type",
            name=op.f("course_term_year_type"),
        ),
    )
    op.create_index(
        op.f("ix_intakes_deadline"), "intakes", ["application_deadline_date"], unique=False
    )

    op.create_table(
        "mentorship_requests",
        sa.Column("student_id", sa.Uuid(), nullable=False),
        sa.Column("mentor_id", sa.Uuid(), nullable=False),
        sa.Column("message_intro", sa.Text(), nullable=False),
        sa.Column(
            "shared_profile_fields",
            sa.JSON().with_variant(postgresql.JSONB(astext_type=sa.Text()), "postgresql"),
            nullable=False,
        ),
        sa.Column("status", sa.String(length=20), nullable=False),
        sa.Column("responded_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_mentorship_requests")),
        sa.CheckConstraint(
            "student_id <> mentor_id", name=op.f("ck_mentorship_requests_distinct_participants")
        ),
        sa.CheckConstraint(
            "status IN ('pending', 'accepted', 'declined', 'cancelled', 'ended')",
            name=op.f("ck_mentorship_requests_status"),
        ),
        sa.ForeignKeyConstraint(
            ["mentor_id"],
            ["mentor_profiles.user_id"],
            name=op.f("fk_mentorship_requests_mentor_id_mentor_profiles"),
            ondelete="CASCADE",
        ),
        sa.ForeignKeyConstraint(
            ["student_id"],
            ["users.id"],
            name=op.f("fk_mentorship_requests_student_id_users"),
            ondelete="CASCADE",
        ),
    )
    op.create_index(
        op.f("ix_mentorship_requests_mentor_status"),
        "mentorship_requests",
        ["mentor_id", "status"],
        unique=False,
    )
    op.create_index(
        op.f("ix_mentorship_requests_student_status"),
        "mentorship_requests",
        ["student_id", "status"],
        unique=False,
    )

    op.create_table(
        "scholarship_eligibility_rules",
        sa.Column("scholarship_id", sa.Uuid(), nullable=False),
        sa.Column("rule_type", sa.String(length=32), nullable=False),
        sa.Column("operator", sa.String(length=24), nullable=False),
        sa.Column(
            "rule_value",
            sa.JSON().with_variant(postgresql.JSONB(astext_type=sa.Text()), "postgresql"),
            nullable=True,
        ),
        sa.Column("is_mandatory", sa.Boolean(), nullable=False),
        sa.Column("display_text", sa.Text(), nullable=False),
        sa.Column("source_id", sa.Uuid(), nullable=True),
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_scholarship_eligibility_rules")),
        sa.CheckConstraint(
            "operator IN ('eq', 'in', 'gte', 'lte', 'exists', 'manual_review')",
            name=op.f("ck_scholarship_eligibility_rules_operator"),
        ),
        sa.CheckConstraint(
            "rule_type IN ('nationality', 'degree_level', 'subject_area', 'min_gpa', 'english_exam', 'work_experience_years', 'financial_need', 'other')",
            name=op.f("ck_scholarship_eligibility_rules_rule_type"),
        ),
        sa.ForeignKeyConstraint(
            ["scholarship_id"],
            ["scholarships.id"],
            name=op.f("fk_scholarship_eligibility_rules_scholarship_id_scholarships"),
            ondelete="CASCADE",
        ),
        sa.ForeignKeyConstraint(
            ["source_id"],
            ["data_sources.id"],
            name=op.f("fk_scholarship_eligibility_rules_source_id_data_sources"),
            ondelete="SET NULL",
        ),
    )
    op.create_index(
        op.f("ix_scholarship_eligibility_rules_scholarship"),
        "scholarship_eligibility_rules",
        ["scholarship_id"],
        unique=False,
    )

    op.create_table(
        "visa_checklist_templates",
        sa.Column("visa_requirement_id", sa.Uuid(), nullable=False),
        sa.Column("stage", sa.String(length=32), nullable=False),
        sa.Column("title", sa.String(length=200), nullable=False),
        sa.Column("description", sa.Text(), nullable=True),
        sa.Column("lead_time_days_before_intake", sa.Integer(), nullable=True),
        sa.Column("is_mandatory", sa.Boolean(), nullable=False),
        sa.Column("sort_order", sa.Integer(), nullable=False),
        sa.Column("source_id", sa.Uuid(), nullable=True),
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_visa_checklist_templates")),
        sa.CheckConstraint(
            "stage IN ('prerequisite', 'admission', 'financial_proof', 'application_submission', 'biometrics_interview', 'pre_departure')",
            name=op.f("ck_visa_checklist_templates_stage"),
        ),
        sa.ForeignKeyConstraint(
            ["source_id"],
            ["data_sources.id"],
            name=op.f("fk_visa_checklist_templates_source_id_data_sources"),
            ondelete="SET NULL",
        ),
        sa.ForeignKeyConstraint(
            ["visa_requirement_id"],
            ["visa_requirements.id"],
            name=op.f("fk_visa_checklist_templates_visa_requirement_id_visa_requirements"),
            ondelete="CASCADE",
        ),
    )
    op.create_index(
        op.f("ix_visa_checklist_templates_visa_order"),
        "visa_checklist_templates",
        ["visa_requirement_id", "sort_order"],
        unique=False,
    )

    op.create_table(
        "applications",
        sa.Column("user_id", sa.Uuid(), nullable=False),
        sa.Column("university_id", sa.Uuid(), nullable=False),
        sa.Column("course_id", sa.Uuid(), nullable=True),
        sa.Column("intake_id", sa.Uuid(), nullable=True),
        sa.Column("target_intake_label", sa.String(length=80), nullable=True),
        sa.Column("user_status", sa.String(length=36), nullable=False),
        sa.Column("application_deadline_date", sa.Date(), nullable=True),
        sa.Column("sop_status", sa.String(length=24), nullable=False),
        sa.Column("lor_status", sa.String(length=24), nullable=False),
        sa.Column("notes", sa.Text(), nullable=True),
        sa.Column("is_archived", sa.Boolean(), nullable=False),
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_applications")),
        sa.CheckConstraint(
            "lor_status IN ('not_started', 'requested', 'in_progress', 'received')",
            name=op.f("ck_applications_lor_status"),
        ),
        sa.CheckConstraint(
            "sop_status IN ('not_started', 'drafting', 'reviewing', 'ready')",
            name=op.f("ck_applications_sop_status"),
        ),
        sa.CheckConstraint(
            "user_status IN ('researching', 'planning', 'in_progress', 'submitted_self_reported', 'offer_received_self_reported', 'declined_self_reported', 'withdrawn', 'archived')",
            name=op.f("ck_applications_user_status"),
        ),
        sa.ForeignKeyConstraint(
            ["course_id"],
            ["courses.id"],
            name=op.f("fk_applications_course_id_courses"),
            ondelete="SET NULL",
        ),
        sa.ForeignKeyConstraint(
            ["intake_id"],
            ["intakes.id"],
            name=op.f("fk_applications_intake_id_intakes"),
            ondelete="SET NULL",
        ),
        sa.ForeignKeyConstraint(
            ["university_id"],
            ["universities.id"],
            name=op.f("fk_applications_university_id_universities"),
            ondelete="RESTRICT",
        ),
        sa.ForeignKeyConstraint(
            ["user_id"],
            ["users.id"],
            name=op.f("fk_applications_user_id_users"),
            ondelete="CASCADE",
        ),
    )
    op.create_index(
        op.f("ix_applications_deadline"),
        "applications",
        ["application_deadline_date"],
        unique=False,
    )
    op.create_index(
        op.f("ix_applications_user_archived"),
        "applications",
        ["user_id", "is_archived"],
        unique=False,
    )

    op.create_table(
        "conversations",
        sa.Column("mentorship_request_id", sa.Uuid(), nullable=True),
        sa.Column("student_id", sa.Uuid(), nullable=False),
        sa.Column("mentor_id", sa.Uuid(), nullable=False),
        sa.Column("status", sa.String(length=20), nullable=False),
        sa.Column("last_message_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_conversations")),
        sa.CheckConstraint(
            "student_id <> mentor_id", name=op.f("ck_conversations_distinct_participants")
        ),
        sa.CheckConstraint(
            "status IN ('active', 'closed', 'blocked')", name=op.f("ck_conversations_status")
        ),
        sa.ForeignKeyConstraint(
            ["mentor_id"],
            ["users.id"],
            name=op.f("fk_conversations_mentor_id_users"),
            ondelete="CASCADE",
        ),
        sa.ForeignKeyConstraint(
            ["mentorship_request_id"],
            ["mentorship_requests.id"],
            name=op.f("fk_conversations_mentorship_request_id_mentorship_requests"),
            ondelete="SET NULL",
        ),
        sa.ForeignKeyConstraint(
            ["student_id"],
            ["users.id"],
            name=op.f("fk_conversations_student_id_users"),
            ondelete="CASCADE",
        ),
        sa.UniqueConstraint(
            "mentorship_request_id", name=op.f("uq_conversations_mentorship_request_id")
        ),
    )
    op.create_index(op.f("ix_conversations_mentor"), "conversations", ["mentor_id"], unique=False)
    op.create_index(op.f("ix_conversations_student"), "conversations", ["student_id"], unique=False)

    op.create_table(
        "financial_plan_items",
        sa.Column("plan_id", sa.Uuid(), nullable=False),
        sa.Column("category", sa.String(length=32), nullable=False),
        sa.Column("label", sa.String(length=160), nullable=False),
        sa.Column("amount", sa.Numeric(precision=14, scale=2), nullable=False),
        sa.Column("currency_code", sa.String(length=3), nullable=False),
        sa.Column("frequency", sa.String(length=24), nullable=False),
        sa.Column("cost_classification", sa.String(length=32), nullable=False),
        sa.Column("is_included", sa.Boolean(), nullable=False),
        sa.Column("sort_order", sa.Integer(), nullable=False),
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_financial_plan_items")),
        sa.CheckConstraint("amount >= 0", name=op.f("ck_financial_plan_items_amount_non_neg")),
        sa.CheckConstraint(
            "category IN ('tuition', 'living_rent', 'living_food', 'living_transport', 'health_insurance', 'visa_fee', 'credential_eval', 'exam_fee', 'application_fee', 'airfare', 'housing_deposit', 'blocked_account_setup', 'fx_transfer_fee', 'scholarship_offset', 'other')",
            name=op.f("ck_financial_plan_items_category"),
        ),
        sa.CheckConstraint(
            "cost_classification IN ('official_requirement', 'verified_information', 'estimated_cost', 'user_input')",
            name=op.f("ck_financial_plan_items_cost_classification"),
        ),
        sa.CheckConstraint(
            "frequency IN ('one_time', 'per_month', 'per_semester', 'per_year')",
            name=op.f("ck_financial_plan_items_frequency"),
        ),
        sa.ForeignKeyConstraint(
            ["plan_id"],
            ["financial_plans.id"],
            name=op.f("fk_financial_plan_items_plan_id_financial_plans"),
            ondelete="CASCADE",
        ),
    )
    op.create_index(
        op.f("ix_financial_plan_items_plan_category"),
        "financial_plan_items",
        ["plan_id", "category"],
        unique=False,
    )

    op.create_table(
        "student_visa_checklist_items",
        sa.Column("user_id", sa.Uuid(), nullable=False),
        sa.Column("visa_requirement_id", sa.Uuid(), nullable=False),
        sa.Column("template_id", sa.Uuid(), nullable=True),
        sa.Column("title", sa.String(length=200), nullable=False),
        sa.Column("status", sa.String(length=20), nullable=False),
        sa.Column("due_date", sa.Date(), nullable=True),
        sa.Column("notes", sa.Text(), nullable=True),
        sa.Column("completed_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_student_visa_checklist_items")),
        sa.CheckConstraint(
            "status IN ('todo', 'in_progress', 'completed', 'not_applicable')",
            name=op.f("ck_student_visa_checklist_items_status"),
        ),
        sa.ForeignKeyConstraint(
            ["template_id"],
            ["visa_checklist_templates.id"],
            name=op.f("fk_student_visa_checklist_items_template_id_visa_checklist_templates"),
            ondelete="SET NULL",
        ),
        sa.ForeignKeyConstraint(
            ["user_id"],
            ["users.id"],
            name=op.f("fk_student_visa_checklist_items_user_id_users"),
            ondelete="CASCADE",
        ),
        sa.ForeignKeyConstraint(
            ["visa_requirement_id"],
            ["visa_requirements.id"],
            name=op.f("fk_student_visa_checklist_items_visa_requirement_id_visa_requirements"),
            ondelete="RESTRICT",
        ),
    )
    op.create_index(
        op.f("ix_student_visa_items_user_visa_status"),
        "student_visa_checklist_items",
        ["user_id", "visa_requirement_id", "status"],
        unique=False,
    )

    op.create_table(
        "application_documents",
        sa.Column("application_id", sa.Uuid(), nullable=False),
        sa.Column("document_id", sa.Uuid(), nullable=False),
        sa.Column(
            "linked_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.PrimaryKeyConstraint(
            "application_id", "document_id", name=op.f("pk_application_documents")
        ),
        sa.ForeignKeyConstraint(
            ["application_id"],
            ["applications.id"],
            name=op.f("fk_application_documents_application_id_applications"),
            ondelete="CASCADE",
        ),
        sa.ForeignKeyConstraint(
            ["document_id"],
            ["documents.id"],
            name=op.f("fk_application_documents_document_id_documents"),
            ondelete="CASCADE",
        ),
    )

    op.create_table(
        "messages",
        sa.Column("conversation_id", sa.Uuid(), nullable=False),
        sa.Column("sender_id", sa.Uuid(), nullable=True),
        sa.Column("body", sa.Text(), nullable=False),
        sa.Column("is_flagged", sa.Boolean(), nullable=False),
        sa.Column("read_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("deleted_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_messages")),
        sa.ForeignKeyConstraint(
            ["conversation_id"],
            ["conversations.id"],
            name=op.f("fk_messages_conversation_id_conversations"),
            ondelete="CASCADE",
        ),
        sa.ForeignKeyConstraint(
            ["sender_id"],
            ["users.id"],
            name=op.f("fk_messages_sender_id_users"),
            ondelete="SET NULL",
        ),
    )
    op.create_index(
        op.f("ix_messages_conversation_created"),
        "messages",
        ["conversation_id", "created_at"],
        unique=False,
    )

    op.create_table(
        "tasks",
        sa.Column("user_id", sa.Uuid(), nullable=False),
        sa.Column("application_id", sa.Uuid(), nullable=True),
        sa.Column("scholarship_id", sa.Uuid(), nullable=True),
        sa.Column("category", sa.String(length=24), nullable=False),
        sa.Column("title", sa.String(length=200), nullable=False),
        sa.Column("description", sa.Text(), nullable=True),
        sa.Column("due_date", sa.Date(), nullable=True),
        sa.Column("priority", sa.String(length=16), nullable=False),
        sa.Column("status", sa.String(length=20), nullable=False),
        sa.Column("source_module", sa.String(length=40), nullable=True),
        sa.Column("completed_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_tasks")),
        sa.CheckConstraint(
            "category IN ('application', 'sop', 'lor', 'exam', 'scholarship', 'finance', 'visa', 'prerequisite', 'general')",
            name=op.f("ck_tasks_category"),
        ),
        sa.CheckConstraint("priority IN ('low', 'medium', 'high')", name=op.f("ck_tasks_priority")),
        sa.CheckConstraint(
            "status IN ('todo', 'in_progress', 'completed', 'skipped')",
            name=op.f("ck_tasks_status"),
        ),
        sa.ForeignKeyConstraint(
            ["application_id"],
            ["applications.id"],
            name=op.f("fk_tasks_application_id_applications"),
            ondelete="CASCADE",
        ),
        sa.ForeignKeyConstraint(
            ["scholarship_id"],
            ["scholarships.id"],
            name=op.f("fk_tasks_scholarship_id_scholarships"),
            ondelete="SET NULL",
        ),
        sa.ForeignKeyConstraint(
            ["user_id"], ["users.id"], name=op.f("fk_tasks_user_id_users"), ondelete="CASCADE"
        ),
    )
    op.create_index(op.f("ix_tasks_application"), "tasks", ["application_id"], unique=False)
    op.create_index(
        op.f("ix_tasks_user_status_due"), "tasks", ["user_id", "status", "due_date"], unique=False
    )

    with op.batch_alter_table("countries") as batch_op:
        batch_op.create_foreign_key(
            op.f("fk_countries_portal_source_data_sources"),
            "data_sources",
            ["default_application_portal_source_id"],
            ["id"],
            ondelete="SET NULL",
        )


def downgrade() -> None:
    with op.batch_alter_table("countries") as batch_op:
        batch_op.drop_constraint(
            op.f("fk_countries_portal_source_data_sources"), type_="foreignkey"
        )

    op.drop_index(op.f("ix_tasks_user_status_due"), table_name="tasks")
    op.drop_index(op.f("ix_tasks_application"), table_name="tasks")
    op.drop_table("tasks")
    op.drop_index(op.f("ix_messages_conversation_created"), table_name="messages")
    op.drop_table("messages")
    op.drop_table("application_documents")
    op.drop_index(
        op.f("ix_student_visa_items_user_visa_status"), table_name="student_visa_checklist_items"
    )
    op.drop_table("student_visa_checklist_items")
    op.drop_index(op.f("ix_financial_plan_items_plan_category"), table_name="financial_plan_items")
    op.drop_table("financial_plan_items")
    op.drop_index(op.f("ix_conversations_student"), table_name="conversations")
    op.drop_index(op.f("ix_conversations_mentor"), table_name="conversations")
    op.drop_table("conversations")
    op.drop_index(op.f("ix_applications_user_archived"), table_name="applications")
    op.drop_index(op.f("ix_applications_deadline"), table_name="applications")
    op.drop_table("applications")
    op.drop_index(
        op.f("ix_visa_checklist_templates_visa_order"), table_name="visa_checklist_templates"
    )
    op.drop_table("visa_checklist_templates")
    op.drop_index(
        op.f("ix_scholarship_eligibility_rules_scholarship"),
        table_name="scholarship_eligibility_rules",
    )
    op.drop_table("scholarship_eligibility_rules")
    op.drop_index(op.f("ix_mentorship_requests_student_status"), table_name="mentorship_requests")
    op.drop_index(op.f("ix_mentorship_requests_mentor_status"), table_name="mentorship_requests")
    op.drop_table("mentorship_requests")
    op.drop_index(op.f("ix_intakes_deadline"), table_name="intakes")
    op.drop_table("intakes")
    op.drop_index(op.f("ix_financial_plans_user_archived"), table_name="financial_plans")
    op.drop_table("financial_plans")
    op.drop_index(op.f("ix_exam_requirements_exam_scope"), table_name="exam_requirements")
    op.drop_table("exam_requirements")
    op.drop_index(op.f("ix_visa_requirements_country_published"), table_name="visa_requirements")
    op.drop_table("visa_requirements")
    op.drop_index(op.f("ix_student_exam_records_user_exam"), table_name="student_exam_records")
    op.drop_table("student_exam_records")
    op.drop_index(op.f("ix_scholarships_deadline"), table_name="scholarships")
    op.drop_index(op.f("ix_scholarships_country_funding"), table_name="scholarships")
    op.drop_table("scholarships")
    op.drop_index(op.f("ix_mentor_profiles_country_status"), table_name="mentor_profiles")
    op.drop_table("mentor_profiles")
    op.drop_index(op.f("ix_courses_university_published"), table_name="courses")
    op.drop_index(op.f("ix_courses_degree_subject"), table_name="courses")
    op.drop_table("courses")
    op.drop_index(op.f("ix_verification_history_entity_created"), table_name="verification_history")
    op.drop_table("verification_history")
    op.drop_index(op.f("ix_universities_country_published"), table_name="universities")
    op.drop_table("universities")
    op.drop_index(op.f("ix_proof_of_funds_rules_country_status"), table_name="proof_of_funds_rules")
    op.drop_table("proof_of_funds_rules")
    op.drop_index(op.f("ix_fx_rates_pair_date"), table_name="fx_rates")
    op.drop_table("fx_rates")
    op.drop_table("exams")
    op.drop_index(op.f("ix_user_sessions_user_expires"), table_name="user_sessions")
    op.drop_table("user_sessions")
    op.drop_table("user_roles")
    op.drop_table("user_blocks")
    op.drop_table("student_profiles")
    op.drop_table("student_preferred_countries")
    op.drop_index(op.f("ix_saved_items_user_type"), table_name="saved_items")
    op.drop_table("saved_items")
    op.drop_table("role_permissions")
    op.drop_index(op.f("ix_notifications_user_read_created"), table_name="notifications")
    op.drop_table("notifications")
    op.drop_index(op.f("ix_documents_user_category"), table_name="documents")
    op.drop_table("documents")
    op.drop_index(op.f("ix_data_sources_status_review_due"), table_name="data_sources")
    op.drop_index(op.f("ix_data_sources_country_type"), table_name="data_sources")
    op.drop_table("data_sources")
    op.drop_index(op.f("ix_content_reports_status_target"), table_name="content_reports")
    op.drop_table("content_reports")
    op.drop_index(op.f("ix_cities_country"), table_name="cities")
    op.drop_table("cities")
    op.drop_index(op.f("ix_auth_tokens_user_purpose"), table_name="auth_tokens")
    op.drop_table("auth_tokens")
    op.drop_index(op.f("ix_admin_audit_logs_entity"), table_name="admin_audit_logs")
    op.drop_index(op.f("ix_admin_audit_logs_actor_created"), table_name="admin_audit_logs")
    op.drop_index(op.f("ix_admin_audit_logs_action"), table_name="admin_audit_logs")
    op.drop_table("admin_audit_logs")
    op.drop_index(op.f("ix_academic_records_user"), table_name="academic_records")
    op.drop_table("academic_records")
    op.drop_index(op.f("ix_users_account_status"), table_name="users")
    op.drop_table("users")
    op.drop_table("roles")
    op.drop_table("permissions")
    op.drop_table("countries")
