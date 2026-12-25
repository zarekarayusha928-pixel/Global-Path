"""Public study-abroad catalog models: countries, cities, universities, courses, intakes,
scholarships, exams, exam requirements, and student saved items.
"""

from __future__ import annotations

import uuid
from datetime import date, datetime
from decimal import Decimal
from typing import Any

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
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base
from app.core.db_types import (
    RELIABILITY_LABELS,
    VERIFICATION_STATUSES,
    CreatedAtMixin,
    JSONType,
    TimestampMixin,
    UUIDPrimaryKeyMixin,
    sql_in,
)

INSTITUTION_TYPES = ("public", "private", "research", "applied_sciences", "other")
DEGREE_LEVELS = ("bachelors", "masters", "phd", "diploma", "certificate")
TUITION_PERIODS = ("per_year", "per_semester", "total_program", "per_credit")
INTAKE_TERMS = ("fall", "winter", "spring", "summer", "rolling", "other")
DEADLINE_TYPES = ("priority", "regular", "international", "rolling", "final")
FUNDING_TYPES = ("full", "partial", "tuition_only", "stipend", "fee_waiver", "other")
RULE_TYPES = (
    "nationality",
    "degree_level",
    "subject_area",
    "min_gpa",
    "english_exam",
    "work_experience_years",
    "financial_need",
    "other",
)
RULE_OPERATORS = ("eq", "in", "gte", "lte", "exists", "manual_review")
EXAM_TYPES = ("english_proficiency", "graduate_admission", "undergraduate_admission", "other")
EXAM_REQ_SCOPES = ("course", "university", "country_visa", "scholarship")
SAVED_ENTITY_TYPES = ("university", "course", "scholarship", "exam")


class Country(TimestampMixin, Base):
    __tablename__ = "countries"
    __table_args__ = (
        CheckConstraint("length(code) = 2 AND code = upper(code)", name="code_iso2"),
        CheckConstraint(
            "length(currency_code) = 3 AND currency_code = upper(currency_code)",
            name="currency_iso3",
        ),
    )

    code: Mapped[str] = mapped_column(String(2), primary_key=True)
    name: Mapped[str] = mapped_column(String(120), nullable=False, unique=True)
    currency_code: Mapped[str] = mapped_column(String(3), nullable=False)
    region: Mapped[str | None] = mapped_column(String(80))
    is_active_mvp: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
    # use_alter avoids circular FK creation ordering with data_sources.country_code
    default_application_portal_source_id: Mapped[uuid.UUID | None] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey(
            "data_sources.id",
            ondelete="SET NULL",
            use_alter=True,
            name="fk_countries_portal_source_data_sources",
        ),
    )
    summary: Mapped[str | None] = mapped_column(Text)

    cities: Mapped[list[City]] = relationship(back_populates="country")


class City(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "cities"
    __table_args__ = (
        UniqueConstraint(
            "country_code",
            "name",
            "state_or_province",
            name="country_name_state",
        ),
        Index("ix_cities_country", "country_code"),
    )

    country_code: Mapped[str] = mapped_column(
        String(2),
        ForeignKey("countries.code", ondelete="RESTRICT"),
        nullable=False,
    )
    name: Mapped[str] = mapped_column(String(120), nullable=False)
    state_or_province: Mapped[str] = mapped_column(String(120), nullable=False, default="")
    is_major_student_hub: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
    cost_tier: Mapped[str | None] = mapped_column(String(32))

    country: Mapped[Country] = relationship(back_populates="cities")


class University(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "universities"
    __table_args__ = (
        CheckConstraint(
            f"institution_type IN {sql_in(INSTITUTION_TYPES)}", name="institution_type"
        ),
        CheckConstraint(
            f"reliability_label IN {sql_in(RELIABILITY_LABELS)}",
            name="reliability_label",
        ),
        CheckConstraint(
            f"verification_status IN {sql_in(VERIFICATION_STATUSES)}",
            name="verification_status",
        ),
        Index("ix_universities_country_published", "country_code", "is_published"),
    )

    slug: Mapped[str] = mapped_column(String(160), nullable=False, unique=True)
    name: Mapped[str] = mapped_column(String(240), nullable=False)
    country_code: Mapped[str] = mapped_column(
        String(2),
        ForeignKey("countries.code", ondelete="RESTRICT"),
        nullable=False,
    )
    city_id: Mapped[uuid.UUID | None] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("cities.id", ondelete="SET NULL"),
    )
    institution_type: Mapped[str] = mapped_column(String(32), nullable=False, default="other")
    official_website_url: Mapped[str | None] = mapped_column(String(2048))
    primary_source_id: Mapped[uuid.UUID | None] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("data_sources.id", ondelete="SET NULL"),
    )
    reliability_label: Mapped[str] = mapped_column(
        String(32),
        nullable=False,
        default="unverified",
    )
    verification_status: Mapped[str] = mapped_column(
        String(24),
        nullable=False,
        default="draft",
    )
    last_checked_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    next_review_due_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    description: Mapped[str | None] = mapped_column(Text)
    is_published: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)

    courses: Mapped[list[Course]] = relationship(
        back_populates="university",
        cascade="all, delete-orphan",
    )


class Course(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "courses"
    __table_args__ = (
        UniqueConstraint("university_id", "slug", name="university_slug"),
        CheckConstraint(f"degree_level IN {sql_in(DEGREE_LEVELS)}", name="degree_level"),
        CheckConstraint("duration_months IS NULL OR duration_months > 0", name="duration_positive"),
        CheckConstraint("tuition_amount IS NULL OR tuition_amount >= 0", name="tuition_non_neg"),
        CheckConstraint(
            f"tuition_period IS NULL OR tuition_period IN {sql_in(TUITION_PERIODS)}",
            name="tuition_period",
        ),
        CheckConstraint(f"tuition_label IN {sql_in(RELIABILITY_LABELS)}", name="tuition_label"),
        CheckConstraint(
            f"verification_status IN {sql_in(VERIFICATION_STATUSES)}",
            name="verification_status",
        ),
        Index("ix_courses_degree_subject", "degree_level", "subject_area"),
        Index("ix_courses_university_published", "university_id", "is_published"),
    )

    university_id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("universities.id", ondelete="CASCADE"),
        nullable=False,
    )
    slug: Mapped[str] = mapped_column(String(160), nullable=False)
    title: Mapped[str] = mapped_column(String(240), nullable=False)
    degree_level: Mapped[str] = mapped_column(String(24), nullable=False)
    subject_area: Mapped[str] = mapped_column(String(120), nullable=False)
    duration_months: Mapped[int | None] = mapped_column(Integer)
    language_of_instruction: Mapped[str | None] = mapped_column(String(80))
    tuition_amount: Mapped[Decimal | None] = mapped_column(Numeric(14, 2))
    tuition_currency: Mapped[str | None] = mapped_column(String(3))
    tuition_period: Mapped[str | None] = mapped_column(String(24))
    tuition_label: Mapped[str] = mapped_column(String(32), nullable=False, default="unverified")
    entry_requirements_summary: Mapped[str | None] = mapped_column(Text)
    # Explicit tri-state: NULL means unknown / confirm on official website.
    accepts_three_year_degree: Mapped[bool | None] = mapped_column(Boolean)
    min_gpa_note: Mapped[str | None] = mapped_column(String(200))
    official_course_url: Mapped[str | None] = mapped_column(String(2048))
    source_id: Mapped[uuid.UUID | None] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("data_sources.id", ondelete="SET NULL"),
    )
    verification_status: Mapped[str] = mapped_column(
        String(24),
        nullable=False,
        default="draft",
    )
    last_checked_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    next_review_due_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    is_published: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)

    university: Mapped[University] = relationship(back_populates="courses")
    intakes: Mapped[list[Intake]] = relationship(
        back_populates="course",
        cascade="all, delete-orphan",
    )


class Intake(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "intakes"
    __table_args__ = (
        UniqueConstraint(
            "course_id",
            "intake_term",
            "intake_year",
            "deadline_type",
            name="course_term_year_type",
        ),
        CheckConstraint(f"intake_term IN {sql_in(INTAKE_TERMS)}", name="intake_term"),
        CheckConstraint("intake_year BETWEEN 2024 AND 2100", name="intake_year_range"),
        CheckConstraint(f"deadline_type IN {sql_in(DEADLINE_TYPES)}", name="deadline_type"),
        CheckConstraint(
            f"verification_status IN {sql_in(VERIFICATION_STATUSES)}",
            name="verification_status",
        ),
        Index("ix_intakes_deadline", "application_deadline_date"),
    )

    course_id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("courses.id", ondelete="CASCADE"),
        nullable=False,
    )
    intake_term: Mapped[str] = mapped_column(String(24), nullable=False)
    intake_year: Mapped[int] = mapped_column(Integer, nullable=False)
    application_open_date: Mapped[date | None] = mapped_column(Date)
    application_deadline_date: Mapped[date | None] = mapped_column(Date)
    deadline_type: Mapped[str] = mapped_column(String(24), nullable=False, default="regular")
    source_id: Mapped[uuid.UUID | None] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("data_sources.id", ondelete="SET NULL"),
    )
    verification_status: Mapped[str] = mapped_column(
        String(24),
        nullable=False,
        default="draft",
    )
    last_checked_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))

    course: Mapped[Course] = relationship(back_populates="intakes")


class Scholarship(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "scholarships"
    __table_args__ = (
        CheckConstraint(f"funding_type IN {sql_in(FUNDING_TYPES)}", name="funding_type"),
        CheckConstraint("award_amount IS NULL OR award_amount >= 0", name="award_non_neg"),
        CheckConstraint(
            f"reliability_label IN {sql_in(RELIABILITY_LABELS)}",
            name="reliability_label",
        ),
        CheckConstraint(
            f"verification_status IN {sql_in(VERIFICATION_STATUSES)}",
            name="verification_status",
        ),
        Index("ix_scholarships_country_funding", "country_code", "funding_type", "is_published"),
        Index("ix_scholarships_deadline", "application_deadline_date"),
    )

    slug: Mapped[str] = mapped_column(String(160), nullable=False, unique=True)
    title: Mapped[str] = mapped_column(String(240), nullable=False)
    provider_name: Mapped[str] = mapped_column(String(200), nullable=False)
    country_code: Mapped[str | None] = mapped_column(
        String(2),
        ForeignKey("countries.code", ondelete="SET NULL"),
    )
    university_id: Mapped[uuid.UUID | None] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("universities.id", ondelete="SET NULL"),
    )
    funding_type: Mapped[str] = mapped_column(String(24), nullable=False)
    award_amount: Mapped[Decimal | None] = mapped_column(Numeric(14, 2))
    award_currency: Mapped[str | None] = mapped_column(String(3))
    award_description: Mapped[str | None] = mapped_column(Text)
    application_deadline_date: Mapped[date | None] = mapped_column(Date)
    applicable_intake: Mapped[str | None] = mapped_column(String(60))
    official_url: Mapped[str | None] = mapped_column(String(2048))
    source_id: Mapped[uuid.UUID | None] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("data_sources.id", ondelete="SET NULL"),
    )
    reliability_label: Mapped[str] = mapped_column(
        String(32),
        nullable=False,
        default="unverified",
    )
    verification_status: Mapped[str] = mapped_column(
        String(24),
        nullable=False,
        default="draft",
    )
    last_checked_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    next_review_due_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    is_published: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)

    eligibility_rules: Mapped[list[ScholarshipEligibilityRule]] = relationship(
        back_populates="scholarship",
        cascade="all, delete-orphan",
    )


class ScholarshipEligibilityRule(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    """Structured deterministic eligibility rule evaluated by the scholarship matcher."""

    __tablename__ = "scholarship_eligibility_rules"
    __table_args__ = (
        CheckConstraint(f"rule_type IN {sql_in(RULE_TYPES)}", name="rule_type"),
        CheckConstraint(f"operator IN {sql_in(RULE_OPERATORS)}", name="operator"),
        Index("ix_scholarship_eligibility_rules_scholarship", "scholarship_id"),
    )

    scholarship_id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("scholarships.id", ondelete="CASCADE"),
        nullable=False,
    )
    rule_type: Mapped[str] = mapped_column(String(32), nullable=False)
    operator: Mapped[str] = mapped_column(String(24), nullable=False)
    rule_value: Mapped[dict[str, Any] | list[Any] | None] = mapped_column(JSONType)
    is_mandatory: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)
    display_text: Mapped[str] = mapped_column(Text, nullable=False)
    source_id: Mapped[uuid.UUID | None] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("data_sources.id", ondelete="SET NULL"),
    )

    scholarship: Mapped[Scholarship] = relationship(back_populates="eligibility_rules")


class Exam(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "exams"
    __table_args__ = (
        CheckConstraint(f"exam_type IN {sql_in(EXAM_TYPES)}", name="exam_type"),
        CheckConstraint(
            "official_fee_amount IS NULL OR official_fee_amount >= 0",
            name="fee_non_neg",
        ),
        CheckConstraint(
            "validity_months IS NULL OR validity_months > 0",
            name="validity_positive",
        ),
        CheckConstraint(
            f"verification_status IN {sql_in(VERIFICATION_STATUSES)}",
            name="verification_status",
        ),
    )

    code: Mapped[str] = mapped_column(String(40), nullable=False, unique=True)
    name: Mapped[str] = mapped_column(String(120), nullable=False)
    exam_type: Mapped[str] = mapped_column(String(32), nullable=False)
    provider_name: Mapped[str] = mapped_column(String(160), nullable=False)
    official_url: Mapped[str] = mapped_column(String(2048), nullable=False)
    scoring_scale: Mapped[str | None] = mapped_column(String(120))
    sections_schema: Mapped[list[str] | dict[str, Any] | None] = mapped_column(JSONType)
    validity_months: Mapped[int | None] = mapped_column(Integer)
    # NULL unless freshly sourced from official provider.
    official_fee_amount: Mapped[Decimal | None] = mapped_column(Numeric(10, 2))
    official_fee_currency: Mapped[str | None] = mapped_column(String(3))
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
    is_published: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)


class ExamRequirement(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    """Unified exam requirement for course, university, scholarship, or country visa acceptance."""

    __tablename__ = "exam_requirements"
    __table_args__ = (
        CheckConstraint(f"scope_type IN {sql_in(EXAM_REQ_SCOPES)}", name="scope_type"),
        # Strict XOR target FK enforcement matching scope_type.
        CheckConstraint(
            "(scope_type = 'course' AND course_id IS NOT NULL "
            "AND university_id IS NULL AND country_code IS NULL AND scholarship_id IS NULL) OR "
            "(scope_type = 'university' AND university_id IS NOT NULL "
            "AND course_id IS NULL AND country_code IS NULL AND scholarship_id IS NULL) OR "
            "(scope_type = 'country_visa' AND country_code IS NOT NULL "
            "AND course_id IS NULL AND university_id IS NULL AND scholarship_id IS NULL) OR "
            "(scope_type = 'scholarship' AND scholarship_id IS NOT NULL "
            "AND course_id IS NULL AND university_id IS NULL AND country_code IS NULL)",
            name="exactly_one_target_matches_scope",
        ),
        CheckConstraint(
            "min_overall_score IS NULL OR min_overall_score >= 0",
            name="min_score_non_neg",
        ),
        CheckConstraint(
            f"verification_status IN {sql_in(VERIFICATION_STATUSES)}",
            name="verification_status",
        ),
        Index("ix_exam_requirements_exam_scope", "exam_id", "scope_type"),
    )

    exam_id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("exams.id", ondelete="RESTRICT"),
        nullable=False,
    )
    scope_type: Mapped[str] = mapped_column(String(24), nullable=False)
    course_id: Mapped[uuid.UUID | None] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("courses.id", ondelete="CASCADE"),
    )
    university_id: Mapped[uuid.UUID | None] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("universities.id", ondelete="CASCADE"),
    )
    country_code: Mapped[str | None] = mapped_column(
        String(2),
        ForeignKey("countries.code", ondelete="CASCADE"),
    )
    scholarship_id: Mapped[uuid.UUID | None] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("scholarships.id", ondelete="CASCADE"),
    )
    is_accepted: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)
    is_mandatory: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
    min_overall_score: Mapped[Decimal | None] = mapped_column(Numeric(6, 2))
    min_section_scores: Mapped[dict[str, Any] | None] = mapped_column(JSONType)
    notes: Mapped[str | None] = mapped_column(Text)
    source_id: Mapped[uuid.UUID | None] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("data_sources.id", ondelete="SET NULL"),
    )
    verification_status: Mapped[str] = mapped_column(
        String(24),
        nullable=False,
        default="draft",
    )
    last_checked_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))


class SavedItem(UUIDPrimaryKeyMixin, CreatedAtMixin, Base):
    """Lightweight polymorphic bookmark table for user-saved catalog items."""

    __tablename__ = "saved_items"
    __table_args__ = (
        UniqueConstraint("user_id", "entity_type", "entity_id", name="user_entity"),
        CheckConstraint(f"entity_type IN {sql_in(SAVED_ENTITY_TYPES)}", name="entity_type"),
        Index("ix_saved_items_user_type", "user_id", "entity_type"),
    )

    user_id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
    )
    entity_type: Mapped[str] = mapped_column(String(24), nullable=False)
    entity_id: Mapped[uuid.UUID] = mapped_column(Uuid(as_uuid=True), nullable=False)
    notes: Mapped[str | None] = mapped_column(Text)
