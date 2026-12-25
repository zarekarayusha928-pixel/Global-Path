"""Authentication REST router (/api/v1/auth)."""

from __future__ import annotations

from fastapi import APIRouter, Depends, Request, Response, status
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.core.database import get_db
from app.core.permissions import AuthContext, require_auth, require_csrf, require_role
from app.core.rate_limit import enforce_rate_limit
from app.modules.auth.schemas import (
    AuthSessionResponse,
    ForgotPasswordRequest,
    GenericMessageResponse,
    LoginRequest,
    RegisterRequest,
    ResetPasswordRequest,
    VerifyEmailRequest,
)
from app.modules.auth.service import (
    login_user,
    logout_session,
    register_student,
    request_password_reset,
    resend_verification,
    reset_password_with_token,
    rotate_or_get_csrf_for_me,
    verify_email_token,
)

router = APIRouter(prefix="/auth", tags=["auth"])


def _set_session_cookie(response: Response, raw_session: str) -> None:
    settings = get_settings()
    response.set_cookie(
        key=settings.session_cookie_name,
        value=raw_session,
        httponly=True,
        secure=settings.cookie_secure,
        samesite="lax",
        max_age=settings.session_ttl_hours * 3600,
        path="/",
    )


def _clear_session_cookie(response: Response) -> None:
    settings = get_settings()
    response.delete_cookie(
        key=settings.session_cookie_name,
        httponly=True,
        secure=settings.cookie_secure,
        samesite="lax",
        path="/",
    )


@router.post("/register", response_model=AuthSessionResponse, status_code=status.HTTP_201_CREATED)
def register(
    payload: RegisterRequest,
    request: Request,
    response: Response,
    db: Session = Depends(get_db),  # noqa: B008
) -> AuthSessionResponse:
    enforce_rate_limit(request, "auth_register", max_requests=10, window_seconds=300)
    user_dto, raw_session, raw_csrf = register_student(
        db,
        payload,
        user_agent=request.headers.get("User-Agent"),
    )
    _set_session_cookie(response, raw_session)
    return AuthSessionResponse(
        user=user_dto,
        csrf_token=raw_csrf,
        message="Account created. Please check your email to verify your address.",
    )


@router.post("/login", response_model=AuthSessionResponse)
def login(
    payload: LoginRequest,
    request: Request,
    response: Response,
    db: Session = Depends(get_db),  # noqa: B008
) -> AuthSessionResponse:
    enforce_rate_limit(
        request,
        "auth_login",
        max_requests=10,
        window_seconds=300,
        subject=payload.email,
    )
    user_dto, raw_session, raw_csrf = login_user(
        db,
        email=payload.email,
        password=payload.password,
        user_agent=request.headers.get("User-Agent"),
    )
    _set_session_cookie(response, raw_session)
    return AuthSessionResponse(
        user=user_dto,
        csrf_token=raw_csrf,
        message="Signed in successfully.",
    )


@router.post("/logout", response_model=GenericMessageResponse)
def logout(
    response: Response,
    auth: AuthContext = Depends(require_csrf),  # noqa: B008
    db: Session = Depends(get_db),  # noqa: B008
) -> GenericMessageResponse:
    logout_session(db, auth.session)
    _clear_session_cookie(response)
    return GenericMessageResponse(message="Signed out successfully.")


@router.get("/me", response_model=AuthSessionResponse)
def me(
    auth: AuthContext = Depends(require_auth),  # noqa: B008
    db: Session = Depends(get_db),  # noqa: B008
) -> AuthSessionResponse:
    user_dto, csrf_token = rotate_or_get_csrf_for_me(db, auth.user, auth.session)
    return AuthSessionResponse(user=user_dto, csrf_token=csrf_token, message="Authenticated.")


@router.post("/verify-email", response_model=GenericMessageResponse)
def verify_email(
    payload: VerifyEmailRequest,
    request: Request,
    db: Session = Depends(get_db),  # noqa: B008
) -> GenericMessageResponse:
    enforce_rate_limit(request, "auth_verify", max_requests=20, window_seconds=300)
    verify_email_token(db, payload.token)
    return GenericMessageResponse(message="Your email address has been verified.")


@router.post("/resend-verification", response_model=GenericMessageResponse)
def resend_email_verification(
    request: Request,
    auth: AuthContext = Depends(require_csrf),  # noqa: B008
    db: Session = Depends(get_db),  # noqa: B008
) -> GenericMessageResponse:
    enforce_rate_limit(
        request,
        "auth_resend_verify",
        max_requests=5,
        window_seconds=300,
        subject=str(auth.user.id),
    )
    resend_verification(db, auth.user)
    return GenericMessageResponse(
        message="If your email is not verified yet, we sent a new verification link."
    )


@router.post("/forgot-password", response_model=GenericMessageResponse)
def forgot_password(
    payload: ForgotPasswordRequest,
    request: Request,
    db: Session = Depends(get_db),  # noqa: B008
) -> GenericMessageResponse:
    enforce_rate_limit(
        request,
        "auth_forgot",
        max_requests=5,
        window_seconds=300,
        subject=payload.email,
    )
    request_password_reset(db, payload.email)
    # Identical generic message prevents email enumeration.
    return GenericMessageResponse(
        message="If an account exists for that email, we sent a password reset link."
    )


@router.post("/reset-password", response_model=GenericMessageResponse)
def reset_password(
    payload: ResetPasswordRequest,
    request: Request,
    response: Response,
    db: Session = Depends(get_db),  # noqa: B008
) -> GenericMessageResponse:
    enforce_rate_limit(request, "auth_reset", max_requests=10, window_seconds=300)
    reset_password_with_token(db, payload.token, payload.new_password)
    _clear_session_cookie(response)
    return GenericMessageResponse(
        message="Your password has been updated. Please sign in with your new password."
    )


@router.get("/admin-check", response_model=GenericMessageResponse)
def admin_access_check(
    auth: AuthContext = Depends(require_role("admin", "reviewer")),  # noqa: B008
) -> GenericMessageResponse:
    """Server-side RBAC verification endpoint (never grants access to student role)."""
    return GenericMessageResponse(
        message=f"Access granted for role(s): {', '.join(sorted(auth.roles))}."
    )
