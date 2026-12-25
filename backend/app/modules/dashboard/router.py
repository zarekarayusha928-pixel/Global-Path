"""Student dashboard summary (/api/v1/dashboard) and public feedback (/api/v1/feedback)."""

from __future__ import annotations

from fastapi import APIRouter, Depends, Request, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.permissions import AuthContext, require_auth
from app.core.rate_limit import enforce_rate_limit
from app.modules.dashboard.schemas import (
    DashboardSummaryDTO,
    FeedbackCreateRequest,
    FeedbackResponseDTO,
)
from app.modules.dashboard.service import get_dashboard_summary, submit_feedback

dashboard_router = APIRouter(prefix="/dashboard", tags=["dashboard"])
feedback_router = APIRouter(prefix="/feedback", tags=["feedback"])


@dashboard_router.get("/summary", response_model=DashboardSummaryDTO)
def read_dashboard_summary(
    auth: AuthContext = Depends(require_auth),  # noqa: B008
    db: Session = Depends(get_db),  # noqa: B008
) -> DashboardSummaryDTO:
    return get_dashboard_summary(db, auth.user)


@feedback_router.post("", response_model=FeedbackResponseDTO, status_code=status.HTTP_201_CREATED)
def create_feedback(
    payload: FeedbackCreateRequest,
    request: Request,
    db: Session = Depends(get_db),  # noqa: B008
) -> FeedbackResponseDTO:
    enforce_rate_limit(request, "public_feedback", max_requests=5, window_seconds=300)
    return submit_feedback(db, payload)
