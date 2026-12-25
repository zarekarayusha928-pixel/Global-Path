"""Composable FastAPI authentication, CSRF, and RBAC permission dependencies."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass

from fastapi import Depends, HTTPException, Request, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.core.database import get_db
from app.core.security import constant_time_equals, hash_token, utc_now
from app.modules.auth.models import Role, User, UserRole, UserSession


@dataclass(frozen=True)
class AuthContext:
    user: User
    session: UserSession
    roles: frozenset[str]


def _ensure_aware_utc(dt):
    """Handle SQLite returning naive UTC datetimes in tests."""
    if dt is not None and dt.tzinfo is None:
        from datetime import UTC

        return dt.replace(tzinfo=UTC)
    return dt


def load_user_roles(db: Session, user_id) -> frozenset[str]:
    rows = db.scalars(
        select(Role.code)
        .join(UserRole, UserRole.role_id == Role.id)
        .where(UserRole.user_id == user_id)
    ).all()
    return frozenset(rows)


def require_auth(
    request: Request,
    db: Session = Depends(get_db),  # noqa: B008
) -> AuthContext:
    """Validate opaque HttpOnly session cookie and return authenticated AuthContext."""
    settings = get_settings()
    raw_session = request.cookies.get(settings.session_cookie_name)
    if not raw_session:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Authentication required. Please sign in.",
        )

    session_row = db.scalar(
        select(UserSession).where(UserSession.token_hash == hash_token(raw_session))
    )
    now = utc_now()
    if (
        session_row is None
        or session_row.revoked_at is not None
        or _ensure_aware_utc(session_row.expires_at) <= now
    ):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Your session has expired. Please sign in again.",
        )

    user = db.get(User, session_row.user_id)
    if user is None or user.account_status in {"deleted", "pending_deletion"}:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Authentication required. Please sign in.",
        )
    if user.account_status == "suspended":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="This account is currently suspended.",
        )

    roles = load_user_roles(db, user.id)
    return AuthContext(user=user, session=session_row, roles=roles)


def require_csrf(
    request: Request,
    auth: AuthContext = Depends(require_auth),  # noqa: B008
) -> AuthContext:
    """Enforce timing-safe X-CSRF-Token check on cookie-authenticated mutations."""
    csrf_header = request.headers.get("X-CSRF-Token")
    if not csrf_header or not auth.session.csrf_token_hash:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Missing CSRF verification token. Refresh and try again.",
        )
    if not constant_time_equals(hash_token(csrf_header), auth.session.csrf_token_hash):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Invalid CSRF verification token. Refresh and try again.",
        )
    return auth


def require_verified_email(
    auth: AuthContext = Depends(require_auth),  # noqa: B008
) -> AuthContext:
    if not auth.user.is_email_verified:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Please verify your email address before continuing.",
        )
    return auth


def require_role(*allowed_roles: str) -> Callable[..., AuthContext]:
    """Server-side RBAC dependency rejecting non-matching roles with HTTP 403."""
    allowed = frozenset(allowed_roles)

    def _checker(auth: AuthContext = Depends(require_auth)) -> AuthContext:  # noqa: B008
        if not (auth.roles & allowed):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="You do not have permission to access this resource.",
            )
        return auth

    return _checker
