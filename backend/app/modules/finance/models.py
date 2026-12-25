"""Financial planner, official proof-of-funds rules, and dated FX rate ORM models."""

from __future__ import annotations

import uuid
from datetime import date, datetime
from decimal import Decimal

from sqlalchemy import (
    Boolean,
    CheckConstraint,
    Date,
    DateTime,
    ForeignKey,
    Index,
    Integer,
    Numeric,
    String,
    Text,
    UniqueConstraint,
    Uuid,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base
from app.core.db_types import (
    VERIFICATION_STATUSES,
    CreatedAtMixin,
    TimestampMixin,
    UUIDPrimaryKeyMixin,
    sql_in,
)

POF_PERIODS = ("per_year", "per_month", "one_time", "university_i20_based")
EXPENSE_CATEGORIES = (
    "tuition",
    "living_rent",
    "living_food",
    "living_transport",
    "health_insurance",
    "visa_fee",
    "credential_eval",
    "exam_fee",
    "application_fee",
    "airfare",
    "housing_deposit",
    "blocked_account_setup",
    "fx_transfer_fee",
    "scholarship_offset",
    "other",
)
COST_FREQUENCIES = ("one_time", "per_month", "per_semester", "per_year")
COST_CLASSIFICATIONS = (
    "official_requirement",
    "verified_information",
    "estimated_cost",
    "user_input",
)


class FxRate(UUIDPrimaryKeyMixin, CreatedAtMixin, Base):
    __tablename__ = "fx_rates"
    __table_args__ = (
        UniqueConstraint(
            "base_currency",
            "quote_currency",
            "rate_date",
            "source_id",
            name="pair_date_source",
        ),
        CheckConstraint("rate > 0", name="rate_positive"),
        CheckConstraint("base_currency <> quote_currency", name="distinct_currencies"),
        Index("ix_fx_rates_pair_date", "base_currency", "quote_currency", "rate_date"),
    )

    base_currency: Mapped[str] = mapped_column(String(3), nullable=False)
    quote_currency: Mapped[str] = mapped_column(String(3), nullable=False)
    rate: Mapped[Decimal] = mapped_column(Numeric(18, 8), nullable=False)
    rate_date: Mapped[date] = mapped_column(Date, nullable=False)
    source_id: Mapped[uuid.UUID | None] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("data_sources.id", ondelete="SET NULL"),
    )
    fetched_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
    )


class ProofOfFundsRule(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    """Official legal minimum financial requirement — kept strictly separate from estimates."""

    __tablename__ = "proof_of_funds_rules"
    __table_args__ = (
        CheckConstraint(f"period IN {sql_in(POF_PERIODS)}", name="period"),
        CheckConstraint("amount IS NULL OR amount >= 0", name="amount_non_neg"),
        CheckConstraint("max_months IS NULL OR max_months > 0", name="max_months_positive"),
        CheckConstraint(
            "holding_period_days IS NULL OR holding_period_days >= 0",
            name="holding_days_non_neg",
        ),
        CheckConstraint(
            f"verification_status IN {sql_in(VERIFICATION_STATUSES)}",
            name="verification_status",
        ),
        Index("ix_proof_of_funds_rules_country_status", "country_code", "verification_status"),
    )

    country_code: Mapped[str] = mapped_column(
        String(2),
        ForeignKey("countries.code", ondelete="RESTRICT"),
        nullable=False,
    )
    region_or_tier: Mapped[str] = mapped_column(String(80), nullable=False, default="national")
    amount: Mapped[Decimal | None] = mapped_column(Numeric(14, 2))
    currency_code: Mapped[str] = mapped_column(String(3), nullable=False)
    period: Mapped[str] = mapped_column(String(24), nullable=False)
    max_months: Mapped[int | None] = mapped_column(Integer)
    holding_period_days: Mapped[int | None] = mapped_column(Integer)
    document_requirements_summary: Mapped[str | None] = mapped_column(Text)
    applicable_intake: Mapped[str | None] = mapped_column(String(60))
    source_id: Mapped[uuid.UUID | None] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("data_sources.id", ondelete="SET NULL"),
    )
    verification_status: Mapped[str] = mapped_column(
        String(24),
        nullable=False,
        default="needs_review",
    )
    last_checked_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    next_review_due_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))


class FinancialPlan(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    """Private student financial plan (strictly isolated by user_id)."""

    __tablename__ = "financial_plans"
    __table_args__ = (
        CheckConstraint("program_duration_months > 0", name="duration_positive"),
        CheckConstraint("available_savings_amount >= 0", name="savings_non_neg"),
        CheckConstraint("planned_loan_amount >= 0", name="loan_non_neg"),
        Index("ix_financial_plans_user_archived", "user_id", "is_archived"),
    )

    user_id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
    )
    name: Mapped[str] = mapped_column(String(160), nullable=False)
    country_code: Mapped[str] = mapped_column(
        String(2),
        ForeignKey("countries.code", ondelete="RESTRICT"),
        nullable=False,
    )
    university_id: Mapped[uuid.UUID | None] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("universities.id", ondelete="SET NULL"),
    )
    course_id: Mapped[uuid.UUID | None] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("courses.id", ondelete="SET NULL"),
    )
    proof_of_funds_rule_id: Mapped[uuid.UUID | None] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("proof_of_funds_rules.id", ondelete="SET NULL"),
    )
    plan_currency: Mapped[str] = mapped_column(String(3), nullable=False, default="INR")
    program_duration_months: Mapped[int] = mapped_column(Integer, nullable=False, default=12)
    available_savings_amount: Mapped[Decimal] = mapped_column(
        Numeric(14, 2),
        nullable=False,
        default=Decimal("0.00"),
    )
    available_savings_currency: Mapped[str] = mapped_column(
        String(3),
        nullable=False,
        default="INR",
    )
    planned_loan_amount: Mapped[Decimal] = mapped_column(
        Numeric(14, 2),
        nullable=False,
        default=Decimal("0.00"),
    )
    planned_loan_currency: Mapped[str] = mapped_column(
        String(3),
        nullable=False,
        default="INR",
    )
    notes: Mapped[str | None] = mapped_column(Text)
    is_archived: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)

    items: Mapped[list[FinancialPlanItem]] = relationship(
        back_populates="plan",
        cascade="all, delete-orphan",
    )


class FinancialPlanItem(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "financial_plan_items"
    __table_args__ = (
        CheckConstraint(f"category IN {sql_in(EXPENSE_CATEGORIES)}", name="category"),
        CheckConstraint("amount >= 0", name="amount_non_neg"),
        CheckConstraint(f"frequency IN {sql_in(COST_FREQUENCIES)}", name="frequency"),
        CheckConstraint(
            f"cost_classification IN {sql_in(COST_CLASSIFICATIONS)}",
            name="cost_classification",
        ),
        Index("ix_financial_plan_items_plan_category", "plan_id", "category"),
    )

    plan_id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("financial_plans.id", ondelete="CASCADE"),
        nullable=False,
    )
    category: Mapped[str] = mapped_column(String(32), nullable=False)
    label: Mapped[str] = mapped_column(String(160), nullable=False)
    amount: Mapped[Decimal] = mapped_column(Numeric(14, 2), nullable=False)
    currency_code: Mapped[str] = mapped_column(String(3), nullable=False)
    frequency: Mapped[str] = mapped_column(String(24), nullable=False, default="one_time")
    cost_classification: Mapped[str] = mapped_column(
        String(32),
        nullable=False,
        default="user_input",
    )
    is_included: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)
    sort_order: Mapped[int] = mapped_column(Integer, nullable=False, default=0)

    plan: Mapped[FinancialPlan] = relationship(back_populates="items")
