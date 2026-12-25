"""Dashboard aggregation and feedback persistence services (100% real DB-backed data)."""

from __future__ import annotations

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.core.security import utc_now
from app.modules.applications.models import Application, Task
from app.modules.auth.models import User
from app.modules.catalog.models import SavedItem
from app.modules.dashboard.models import FeedbackMessage
from app.modules.dashboard.schemas import (
    ApplicationProgressDTO,
    DashboardSummaryDTO,
    FeedbackCreateRequest,
    FeedbackResponseDTO,
    FinancialSummaryDTO,
    MissingProfileItemDTO,
    ProfileCompletionDTO,
    RecommendedStepDTO,
    UpcomingDeadlineDTO,
)
from app.modules.finance.models import FinancialPlan
from app.modules.profile.models import AcademicRecord, StudentPreferredCountry, StudentProfile


def get_dashboard_summary(db: Session, user: User) -> DashboardSummaryDTO:
    """Compute strictly owner-scoped dashboard metrics from real DB rows (zero fake data)."""
    profile = db.get(StudentProfile, user.id)
    preferred_count = (
        db.scalar(
            select(func.count())
            .select_from(StudentPreferredCountry)
            .where(StudentPreferredCountry.user_id == user.id)
        )
        or 0
    )
    academic_count = (
        db.scalar(
            select(func.count())
            .select_from(AcademicRecord)
            .where(AcademicRecord.user_id == user.id)
        )
        or 0
    )

    # Profile completion checklist (10 real, transparent items)
    checks: list[tuple[str, str, bool, str]] = [
        ("display_name", "Full name", bool(profile and profile.display_name), "/profile/edit"),
        ("email_verified", "Verified email address", user.is_email_verified, "/profile"),
        (
            "current_education_level",
            "Current education level",
            bool(profile and profile.current_education_level),
            "/profile/edit",
        ),
        (
            "academic_record",
            "At least one academic qualification",
            academic_count > 0,
            "/profile",
        ),
        (
            "intended_degree",
            "Intended degree",
            bool(profile and profile.intended_degree_level),
            "/profile/edit",
        ),
        (
            "intended_subject",
            "Intended course or field",
            bool(profile and profile.intended_subject),
            "/profile/edit",
        ),
        ("preferred_countries", "Preferred study countries", preferred_count > 0, "/profile/edit"),
        (
            "budget_range",
            "Approximate budget range",
            bool(
                profile
                and (
                    profile.approx_budget_amount is not None
                    or profile.approx_budget_max_amount is not None
                )
            ),
            "/profile/edit",
        ),
        (
            "english_exam_status",
            "English-language exam status",
            bool(profile and profile.english_exam_status != "not_started"),
            "/profile/edit",
        ),
        (
            "intended_intake",
            "Intended intake term and year",
            bool(profile and profile.target_intake_term and profile.target_intake_year),
            "/profile/edit",
        ),
    ]

    completed_fields = sum(1 for _, _, ok, _ in checks if ok)
    total_fields = len(checks)
    missing_items = [
        MissingProfileItemDTO(key=key, label=label, action_url=url)
        for key, label, ok, url in checks
        if not ok
    ]
    percentage = round((completed_fields / total_fields) * 100) if total_fields else 0

    # Saved catalog items
    saved_universities_count = (
        db.scalar(
            select(func.count())
            .select_from(SavedItem)
            .where(
                SavedItem.user_id == user.id,
                SavedItem.entity_type.in_(("university", "course")),
            )
        )
        or 0
    )
    saved_scholarships_count = (
        db.scalar(
            select(func.count())
            .select_from(SavedItem)
            .where(
                SavedItem.user_id == user.id,
                SavedItem.entity_type == "scholarship",
            )
        )
        or 0
    )

    # Applications summary (user-entered statuses only)
    app_rows = db.scalars(
        select(Application).where(
            Application.user_id == user.id, Application.is_archived.is_(False)
        )
    ).all()
    planning_count = sum(1 for a in app_rows if a.user_status in {"researching", "planning"})
    in_progress_count = sum(1 for a in app_rows if a.user_status == "in_progress")
    submitted_count = sum(1 for a in app_rows if a.user_status == "submitted_self_reported")
    offers_count = sum(1 for a in app_rows if a.user_status == "offer_received_self_reported")

    # Pending document-related tasks (SOP, LOR, or application checklist items)
    pending_documents_count = (
        db.scalar(
            select(func.count())
            .select_from(Task)
            .where(
                Task.user_id == user.id,
                Task.category.in_(("application", "sop", "lor", "visa")),
                Task.status.in_(("todo", "in_progress")),
            )
        )
        or 0
    )

    # Upcoming deadlines from real tasks + applications
    task_deadlines = db.scalars(
        select(Task)
        .where(
            Task.user_id == user.id,
            Task.status.in_(("todo", "in_progress")),
            Task.due_date.is_not(None),
        )
        .order_by(Task.due_date.asc())
        .limit(5)
    ).all()
    deadlines: list[UpcomingDeadlineDTO] = [
        UpcomingDeadlineDTO(
            id=t.id,
            title=t.title,
            category=t.category,
            due_date=t.due_date,  # type: ignore[arg-type]
            source_type="task",
        )
        for t in task_deadlines
    ]
    for a in app_rows:
        if a.application_deadline_date is not None:
            deadlines.append(
                UpcomingDeadlineDTO(
                    id=a.id,
                    title=f"Application deadline ({a.target_intake_label or 'Planned intake'})",
                    category="application",
                    due_date=a.application_deadline_date,
                    source_type="application",
                )
            )
    deadlines.sort(key=lambda d: d.due_date)
    deadlines = deadlines[:5]

    # Financial plans summary
    plan_count = (
        db.scalar(
            select(func.count())
            .select_from(FinancialPlan)
            .where(FinancialPlan.user_id == user.id, FinancialPlan.is_archived.is_(False))
        )
        or 0
    )
    latest_plan = db.scalar(
        select(FinancialPlan)
        .where(FinancialPlan.user_id == user.id, FinancialPlan.is_archived.is_(False))
        .order_by(FinancialPlan.updated_at.desc())
        .limit(1)
    )

    # Real rule-driven recommended next steps (zero fabricated scores)
    steps: list[RecommendedStepDTO] = []
    if not user.is_email_verified:
        steps.append(
            RecommendedStepDTO(
                key="verify_email",
                title="Verify your email address",
                description="Confirm your email to protect your account and unlock future modules.",
                action_label="Open profile",
                action_url="/profile",
                priority="high",
            )
        )
    if profile is None or profile.onboarding_completed_at is None:
        steps.append(
            RecommendedStepDTO(
                key="complete_setup",
                title="Complete your profile setup wizard",
                description="Add your intended degree, countries, budget range, and intake target.",
                action_label="Start setup",
                action_url="/profile/setup",
                priority="high",
            )
        )
    if academic_count == 0:
        steps.append(
            RecommendedStepDTO(
                key="add_academics",
                title="Add your academic qualifications",
                description=(
                    "Record your degrees and grades privately for future eligibility checks."
                ),
                action_label="Add qualification",
                action_url="/profile",
                priority="medium",
            )
        )
    if profile and (
        profile.approx_budget_amount is None and profile.approx_budget_max_amount is None
    ):
        steps.append(
            RecommendedStepDTO(
                key="set_budget",
                title="Enter your approximate budget range",
                description="Keep an honest baseline ready before comparing countries and costs.",
                action_label="Edit budget",
                action_url="/profile/edit",
                priority="medium",
            )
        )
    if not steps:
        steps.append(
            RecommendedStepDTO(
                key="explore_modules",
                title="Review your profile and upcoming modules",
                description=(
                    "Your profile foundation is complete. Check privacy controls or share feedback."
                ),
                action_label="View profile",
                action_url="/profile",
                priority="low",
            )
        )

    return DashboardSummaryDTO(
        user_name=profile.display_name if profile else None,
        is_email_verified=user.is_email_verified,
        profile_completion=ProfileCompletionDTO(
            completed_fields=completed_fields,
            total_fields=total_fields,
            percentage=percentage,
            missing_items=missing_items,
        ),
        saved_universities_count=saved_universities_count,
        saved_scholarships_count=saved_scholarships_count,
        upcoming_deadlines=deadlines,
        application_progress=ApplicationProgressDTO(
            stage=profile.application_progress_stage if profile else "exploring",
            total_applications=len(app_rows),
            planning_count=planning_count,
            in_progress_count=in_progress_count,
            submitted_count=submitted_count,
            offers_count=offers_count,
        ),
        pending_documents_count=pending_documents_count,
        financial_summary=FinancialSummaryDTO(
            plan_count=plan_count,
            latest_plan_name=latest_plan.name if latest_plan else None,
            latest_plan_currency=latest_plan.plan_currency if latest_plan else None,
            approx_budget_min=(
                str(profile.approx_budget_amount)
                if profile and profile.approx_budget_amount is not None
                else None
            ),
            approx_budget_max=(
                str(profile.approx_budget_max_amount)
                if profile and profile.approx_budget_max_amount is not None
                else None
            ),
            approx_budget_currency=(
                profile.approx_budget_currency or profile.preferred_currency if profile else None
            ),
        ),
        recommended_next_steps=steps[:4],
        generated_at=utc_now(),
    )


def submit_feedback(
    db: Session,
    payload: FeedbackCreateRequest,
    user: User | None = None,
) -> FeedbackResponseDTO:
    row = FeedbackMessage(
        user_id=user.id if user else None,
        name=payload.name,
        email=payload.email,
        category=payload.category,
        message=payload.message,
        status="new",
    )
    db.add(row)
    db.commit()
    db.refresh(row)
    return FeedbackResponseDTO(
        id=row.id,
        status=row.status,
        message="Thank you — your feedback has been saved for review.",
    )
