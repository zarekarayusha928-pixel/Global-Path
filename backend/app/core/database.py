"""SQLAlchemy engine, declarative Base, session factory, and DB readiness probe."""

from collections.abc import Generator

from sqlalchemy import MetaData, create_engine, text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

from app.core.config import get_settings

# Deterministic naming convention for Alembic migrations & PostgreSQL constraints.
NAMING_CONVENTION = {
    "ix": "ix_%(column_0_label)s",
    "uq": "uq_%(table_name)s_%(column_0_N_name)s",
    "ck": "ck_%(table_name)s_%(constraint_name)s",
    "fk": "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s",
    "pk": "pk_%(table_name)s",
}


class Base(DeclarativeBase):
    """Base class for all GlobalPath SQLAlchemy ORM models."""

    metadata = MetaData(naming_convention=NAMING_CONVENTION)


settings = get_settings()

_connect_args = {"connect_timeout": 3} if settings.database_url.startswith("postgresql") else {}

# Use conservative pool settings; pool_pre_ping avoids stale connection errors.
engine = create_engine(
    settings.database_url,
    pool_pre_ping=True,
    connect_args=_connect_args,
    future=True,
)

SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False, expire_on_commit=False)


def get_db() -> Generator[Session, None, None]:
    """FastAPI dependency yielding a scoped SQLAlchemy session."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def check_database_connection() -> tuple[bool, str]:
    """
    Execute a lightweight `SELECT 1` probe against the configured PostgreSQL database.
    Returns (is_connected, safe_status_message) without leaking credentials or stack traces.
    """
    try:
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
        return True, "connected"
    except SQLAlchemyError:
        return False, "unavailable"
    except Exception:
        return False, "unavailable"
