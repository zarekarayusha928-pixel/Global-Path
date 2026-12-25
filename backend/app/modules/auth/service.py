"""Authentication domain service: registration, login, sessions, verification, password reset."""

from __future__ import annotations

import logging
import uuid

from fastapi import HTTPException, status
from sqlalchemy import select, update
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.core.db_types import DEFAULT_NOTIFICATION_PREFERENCES, DEFAULT_PRIVACY_SETTINGS
from app.core.email import EmailMessage, email_provider
from app.core.permissions import _ensure_aware_utc, load_user_roles
from app.core.security import (
    expires_in_hours,
    expires_in_minutes,
    generate_opaque_token,
    hash_password,
    hash_token,
    normalize_email,
    utc_now,
    verify_password,
)
from app.modules.auth.models import AuthToken, Role, User, UserRole, UserSession
from app.modules.auth.schemas import RegisterRequest, UserSummaryDTO
from app.modules.profile.models import StudentProfile

logger = logging.getLogger("globalpath.auth")

# Dummy hash keeps timing roughly equal when login email does not exist.
_DUMMY_HASH = hash_password("DummyTimingGuard!2026")


def _build_user_dto(db: Session, user: User) -> UserSummaryDTO:
    profile = db.get(StudentProfile, user.id)
    roles = sorted(load_user_roles(db, user.id))
    return UserSummaryDTO(
        id=user.id,
        email=user.email,
        full_name=profile.display_name if profile else None,
        is_email_verified=user.is_email_verified,
        roles=roles,
        onboarding_completed=bool(profile and profile.onboarding_completed_at is not None),
        created_at=user.created_at,
    )


def _create_session(
    db: Session,
    user_id: uuid.UUID,
    user_agent: str | None = None,
) -> tuple[str, str]:
    settings = get_settings()
    raw_session = generate_opaque_token(32)
    raw_csrf = generate_opaque_token(24)
    session_row = UserSession(
        user_id=user_id,
        token_hash=hash_token(raw_session),
        csrf_token_hash=hash_token(raw_csrf),
        user_agent_summary=(user_agent or "")[:250] or None,
        expires_at=expires_in_hours(settings.session_ttl_hours),
        last_used_at=utc_now(),
    )
    db.add(session_row)
    db.flush()
    return raw_session, raw_csrf


def _issue_auth_token(db: Session, user: User, purpose: str) -> str:
    settings = get_settings()
    # Invalidate prior unused tokens of the same purpose.
    db.execute(
        update(AuthToken)
        .where(
            AuthToken.user_id == user.id, AuthToken.purpose == purpose, AuthToken.used_at.is_(None)
        )
        .values(used_at=utc_now())
    )
    raw_token = generate_opaque_token(32)
    exp = (
        expires_in_hours(settings.verify_token_ttl_hours)
        if purpose == "email_verification"
        else expires_in_minutes(settings.reset_token_ttl_minutes)
    )
    db.add(
        AuthToken(
            user_id=user.id,
            purpose=purpose,
            token_hash=hash_token(raw_token),
            expires_at=exp,
        )
    )
    db.flush()

    route = "verify-email" if purpose == "email_verification" else "reset-password"
    subject = (
        "Verify your GlobalPath email"
        if purpose == "email_verification"
        else "Reset your GlobalPath password"
    )
    email_provider.send(
        EmailMessage(
            to_email=user.email,
            subject=subject,
            purpose=purpose,
            action_url=f"{settings.frontend_base_url.rstrip('/')}/{route}?token={raw_token}",
            raw_token_for_dev_tests=raw_token,
        )
    )
    return raw_token


def register_student(
    db: Session,
    payload: RegisterRequest,
    user_agent: str | None = None,
) -> tuple[UserSummaryDTO, str, str]:
    email = normalize_email(payload.email)
    existing = db.scalar(select(User).where(User.email == email))
    if existing is not None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="An account with this email already exists. Try signing in instead.",
        )

    user = User(
        email=email,
        password_hash=hash_password(payload.password),
        is_email_verified=False,
        age_confirmed_18_plus=True,
        account_status="active",
    )
    db.add(user)
    db.flush()

    student_role = db.scalar(select(Role).where(Role.code == "student"))
    if student_role is None:
        student_role = Role(
            code="student",
            name="Student",
            description="Standard authenticated learner managing private plans.",
            is_system=True,
        )
        db.add(student_role)
        db.flush()

    db.add(UserRole(user_id=user.id, role_id=student_role.id))
    db.add(
        StudentProfile(
            user_id=user.id,
            display_name=payload.full_name,
            preferred_currency="INR",
            privacy_settings=dict(DEFAULT_PRIVACY_SETTINGS),
            notification_preferences=dict(DEFAULT_NOTIFICATION_PREFERENCES),
        )
    )

    raw_session, raw_csrf = _create_session(db, user.id, user_agent=user_agent)
    _issue_auth_token(db, user, "email_verification")
    db.commit()
    db.refresh(user)
    return _build_user_dto(db, user), raw_session, raw_csrf


def login_user(
    db: Session,
    email: str,
    password: str,
    user_agent: str | None = None,
) -> tuple[UserSummaryDTO, str, str]:
    normalized = normalize_email(email)
    user = db.scalar(select(User).where(User.email == normalized))

    if user is None:
        verify_password(password, _DUMMY_HASH)
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password.",
        )

    if not verify_password(password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password.",
        )

    if user.account_status in {"deleted", "pending_deletion"}:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password.",
        )

    if user.account_status == "suspended":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="This account is currently suspended.",
        )

    raw_session, raw_csrf = _create_session(db, user.id, user_agent=user_agent)
    db.commit()
    return _build_user_dto(db, user), raw_session, raw_csrf


def logout_session(db: Session, session_row: UserSession) -> None:
    session_row.revoked_at = utc_now()
    db.commit()


def rotate_or_get_csrf_for_me(
    db: Session, user: User, session_row: UserSession
) -> tuple[UserSummaryDTO, str]:
    # Issue a fresh CSRF token bound to the active session when hydrating /auth/me after reload.
    new_csrf = generate_opaque_token(24)
    session_row.csrf_token_hash = hash_token(new_csrf)
    session_row.last_used_at = utc_now()
    db.commit()
    return _build_user_dto(db, user), new_csrf


def verify_email_token(db: Session, raw_token: str) -> None:
    token_row = db.scalar(
        select(AuthToken).where(
            AuthToken.token_hash == hash_token(raw_token),
            AuthToken.purpose == "email_verification",
        )
    )
    now = utc_now()
    if (
        token_row is None
        or token_row.used_at is not None
        or _ensure_aware_utc(token_row.expires_at) <= now
    ):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="This verification link is invalid or has expired.",
        )

    user = db.get(User, token_row.user_id)
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="This verification link is invalid or has expired.",
        )

    token_row.used_at = now
    user.is_email_verified = True
    user.email_verified_at = now
    db.commit()


def resend_verification(db: Session, user: User) -> None:
    if user.is_email_verified:
        return
    _issue_auth_token(db, user, "email_verification")
    db.commit()


def request_password_reset(db: Session, email: str) -> None:
    """Always succeeds silently to avoid revealing whether an account exists."""
    user = db.scalar(select(User).where(User.email == normalize_email(email)))
    if user is not None and user.account_status == "active":
        _issue_auth_token(db, user, "password_reset")
        db.commit()


def reset_password_with_token(db: Session, raw_token: str, new_password: str) -> None:
    token_row = db.scalar(
        select(AuthToken).where(
            AuthToken.token_hash == hash_token(raw_token),
            AuthToken.purpose == "password_reset",
        )
    )
    now = utc_now()
    if (
        token_row is None
        or token_row.used_at is not None
        or _ensure_aware_utc(token_row.expires_at) <= now
    ):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="This password reset link is invalid or has expired.",
        )

    user = db.get(User, token_row.user_id)
    if user is None or user.account_status != "active":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="This password reset link is invalid or has expired.",
        )

    user.password_hash = hash_password(new_password)
    token_row.used_at = now
    # Security rule: revoke ALL active sessions on password reset.
    db.execute(
        update(UserSession)
        .where(UserSession.user_id == user.id, UserSession.revoked_at.is_(None))
        .values(revoked_at=now)
    )
    db.commit()
    logger.info("password_reset_completed", extra={"extra_fields": {"user_id": str(user.id)}})
