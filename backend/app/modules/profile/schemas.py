"""Pydantic v2 schemas for student profiles, academic records, and privacy settings."""

from __future__ import annotations

import uuid
from datetime import datetime
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

DegreeLevel = Literal["bachelors", "masters", "phd", "diploma", "certificate"]
IntakeTerm = Literal["fall", "winter", "spring", "summer", "rolling", "other"]
EnglishExamStatus = Literal["not_started", "preparing", "booked", "taken", "exempt_unsure"]
ApplicationProgressStage = Literal[
    "exploring",
    "shortlisting",
    "preparing_exams",
    "preparing_documents",
    "applying",
    "awaiting_decisions",
    "admitted_visa_prep",
]
AcademicRecordType = Literal["secondary", "undergraduate", "postgraduate", "diploma", "other"]


class PrivacySettingsDTO(BaseModel):
    share_academics_by_default: bool = False
    share_budget_by_default: bool = False
    share_exam_scores_by_default: bool = False
    share_applications_by_default: bool = False
    share_documents_by_default: bool = False
    allow_mentor_messages: bool = True


class NotificationPreferencesDTO(BaseModel):
    in_app_deadlines: bool = True
    in_app_stale_sources: bool = True
    in_app_mentorship: bool = True
    email_deadlines: bool = False
    email_stale_sources: bool = False
    email_mentorship: bool = False


class AcademicRecordCreateRequest(BaseModel):
    record_type: AcademicRecordType
    degree_name: str = Field(min_length=1, max_length=160)
    institution_name: str | None = Field(default=None, max_length=200)
    field_of_study: str | None = Field(default=None, max_length=120)
    country_code: str | None = Field(default=None, min_length=2, max_length=2)
    duration_years: Decimal | None = Field(default=None, gt=0, le=10)
    completion_year: int | None = Field(default=None, ge=1970, le=2050)
    grading_scale: str | None = Field(default=None, max_length=40)
    score_value: Decimal | None = Field(default=None, ge=0, le=1000)
    score_max: Decimal | None = Field(default=None, gt=0, le=1000)
    backlogs_count: int | None = Field(default=None, ge=0, le=100)
    is_primary: bool = False
    is_private: bool = True

    @field_validator("country_code")
    @classmethod
    def upper_country(cls, value: str | None) -> str | None:
        return value.upper() if value else None

    @model_validator(mode="after")
    def score_within_max(self) -> AcademicRecordCreateRequest:
        if (
            self.score_value is not None
            and self.score_max is not None
            and self.score_value > self.score_max
        ):
            raise ValueError("Score value cannot exceed the maximum scale value.")
        return self


class AcademicRecordUpdateRequest(BaseModel):
    record_type: AcademicRecordType | None = None
    degree_name: str | None = Field(default=None, min_length=1, max_length=160)
    institution_name: str | None = Field(default=None, max_length=200)
    field_of_study: str | None = Field(default=None, max_length=120)
    country_code: str | None = Field(default=None, min_length=2, max_length=2)
    duration_years: Decimal | None = Field(default=None, gt=0, le=10)
    completion_year: int | None = Field(default=None, ge=1970, le=2050)
    grading_scale: str | None = Field(default=None, max_length=40)
    score_value: Decimal | None = Field(default=None, ge=0, le=1000)
    score_max: Decimal | None = Field(default=None, gt=0, le=1000)
    backlogs_count: int | None = Field(default=None, ge=0, le=100)
    is_primary: bool | None = None
    is_private: bool | None = None

    @field_validator("country_code")
    @classmethod
    def upper_country(cls, value: str | None) -> str | None:
        return value.upper() if value else None


class AcademicRecordDTO(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    record_type: str
    degree_name: str
    institution_name: str | None
    field_of_study: str | None
    country_code: str | None
    duration_years: str | None
    completion_year: int | None
    grading_scale: str | None
    score_value: str | None
    score_max: str | None
    backlogs_count: int | None
    is_primary: bool
    is_private: bool


class ProfileUpdateRequest(BaseModel):
    display_name: str | None = Field(default=None, min_length=1, max_length=120)
    phone_number: str | None = Field(default=None, max_length=32)
    current_education_level: str | None = Field(default=None, max_length=64)
    preferred_currency: str = Field(default="INR", min_length=3, max_length=3)
    home_country_code: str | None = Field(default=None, min_length=2, max_length=2)
    intended_degree_level: DegreeLevel | None = None
    intended_subject: str | None = Field(default=None, max_length=120)
    target_intake_term: IntakeTerm | None = None
    target_intake_year: int | None = Field(default=None, ge=2024, le=2100)
    approx_budget_amount: Decimal | None = Field(default=None, ge=0)
    approx_budget_max_amount: Decimal | None = Field(default=None, ge=0)
    approx_budget_currency: str | None = Field(default=None, min_length=3, max_length=3)
    english_exam_status: EnglishExamStatus = "not_started"
    application_progress_stage: ApplicationProgressStage = "exploring"
    preferred_country_codes: list[str] = Field(default_factory=list, max_length=10)
    complete_onboarding: bool = False

    @field_validator("preferred_currency", "approx_budget_currency")
    @classmethod
    def upper_currency(cls, value: str | None) -> str | None:
        return value.upper() if value else None

    @field_validator("home_country_code")
    @classmethod
    def upper_home_country(cls, value: str | None) -> str | None:
        return value.upper() if value else None

    @field_validator("preferred_country_codes")
    @classmethod
    def normalize_countries(cls, value: list[str]) -> list[str]:
        seen: list[str] = []
        for code in value:
            cleaned = code.strip().upper()
            if len(cleaned) != 2:
                raise ValueError("Country codes must be 2-letter ISO codes.")
            if cleaned not in seen:
                seen.append(cleaned)
        return seen

    @model_validator(mode="after")
    def validate_budget_range(self) -> ProfileUpdateRequest:
        if (
            self.approx_budget_amount is not None
            and self.approx_budget_max_amount is not None
            and self.approx_budget_max_amount < self.approx_budget_amount
        ):
            raise ValueError("Maximum budget must be greater than or equal to minimum budget.")
        return self


class CountryOptionDTO(BaseModel):
    code: str
    name: str
    currency_code: str
    is_active_mvp: bool


class StudentProfileDTO(BaseModel):
    user_id: uuid.UUID
    email: str
    is_email_verified: bool
    roles: list[str]
    display_name: str | None
    phone_number: str | None
    current_education_level: str | None
    preferred_currency: str
    home_country_code: str | None
    intended_degree_level: str | None
    intended_subject: str | None
    target_intake_term: str | None
    target_intake_year: int | None
    approx_budget_amount: str | None
    approx_budget_max_amount: str | None
    approx_budget_currency: str | None
    english_exam_status: str
    application_progress_stage: str
    preferred_country_codes: list[str]
    privacy_settings: PrivacySettingsDTO
    notification_preferences: NotificationPreferencesDTO
    academic_records: list[AcademicRecordDTO]
    onboarding_completed_at: datetime | None
    updated_at: datetime
