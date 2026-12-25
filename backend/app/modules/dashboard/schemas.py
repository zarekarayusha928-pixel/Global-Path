"""Pydantic schemas for student dashboard summary and public feedback submissions."""

from __future__ import annotations

import re
import uuid
from datetime import date, datetime
from typing import Literal

from pydantic import BaseModel, Field, field_validator

FeedbackCategory = Literal["general", "bug_report", "data_correction", "feature_idea", "privacy"]

_EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


class MissingProfileItemDTO(BaseModel):
    key: str
    label: str
    action_url: str


class ProfileCompletionDTO(BaseModel):
    completed_fields: int
    total_fields: int
    percentage: int
    missing_items: list[MissingProfileItemDTO]


class UpcomingDeadlineDTO(BaseModel):
    id: uuid.UUID
    title: str
    category: str
    due_date: date
    source_type: Literal["task", "application"]


class ApplicationProgressDTO(BaseModel):
    stage: str
    total_applications: int
    planning_count: int
    in_progress_count: int
    submitted_count: int
    offers_count: int


class FinancialSummaryDTO(BaseModel):
    plan_count: int
    latest_plan_name: str | None
    latest_plan_currency: str | None
    approx_budget_min: str | None
    approx_budget_max: str | None
    approx_budget_currency: str | None


class RecommendedStepDTO(BaseModel):
    key: str
    title: str
    description: str
    action_label: str
    action_url: str
    priority: Literal["high", "medium", "low"]


class DashboardSummaryDTO(BaseModel):
    user_name: str | None
    is_email_verified: bool
    profile_completion: ProfileCompletionDTO
    saved_universities_count: int
    saved_scholarships_count: int
    upcoming_deadlines: list[UpcomingDeadlineDTO]
    application_progress: ApplicationProgressDTO
    pending_documents_count: int
    financial_summary: FinancialSummaryDTO
    recommended_next_steps: list[RecommendedStepDTO]
    generated_at: datetime


class FeedbackCreateRequest(BaseModel):
    name: str = Field(min_length=1, max_length=120)
    email: str = Field(min_length=3, max_length=320)
    category: FeedbackCategory = "general"
    message: str = Field(min_length=10, max_length=2500)

    @field_validator("name")
    @classmethod
    def clean_name(cls, value: str) -> str:
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("Enter your name.")
        return cleaned

    @field_validator("email")
    @classmethod
    def clean_email(cls, value: str) -> str:
        cleaned = value.strip().lower()
        if not _EMAIL_RE.match(cleaned):
            raise ValueError("Enter a valid email address.")
        return cleaned

    @field_validator("message")
    @classmethod
    def clean_message(cls, value: str) -> str:
        cleaned = value.strip()
        if len(cleaned) < 10:
            raise ValueError("Please include at least 10 characters in your message.")
        return cleaned


class FeedbackResponseDTO(BaseModel):
    id: uuid.UUID
    message: str
    status: str
