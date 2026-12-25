"""Typed environment-based configuration for GlobalPath API."""

from functools import lru_cache

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    app_name: str = "GlobalPath API"
    app_env: str = Field(default="development", pattern="^(development|staging|production|test)$")
    app_debug: bool = False
    api_v1_prefix: str = "/api/v1"

    database_url: str = "postgresql+psycopg://globalpath:globalpath@localhost:5432/globalpath"
    allowed_origins: str = "http://localhost:5173,http://127.0.0.1:5173"
    log_level: str = "INFO"

    # Auth / session settings (cookie auth + CSRF)
    session_cookie_name: str = "gp_session"
    session_ttl_hours: int = 24 * 7  # 7 days
    verify_token_ttl_hours: int = 24
    reset_token_ttl_minutes: int = 60
    rate_limit_enabled: bool = True
    frontend_base_url: str = "http://localhost:5173"

    @property
    def cookie_secure(self) -> bool:
        return self.app_env in {"staging", "production"}

    @field_validator("log_level")
    @classmethod
    def normalize_log_level(cls, value: str) -> str:
        upper = value.upper()
        if upper not in {"DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"}:
            raise ValueError("LOG_LEVEL must be one of DEBUG, INFO, WARNING, ERROR, CRITICAL")
        return upper

    @property
    def cors_origins(self) -> list[str]:
        origins = [origin.strip() for origin in self.allowed_origins.split(",") if origin.strip()]
        if self.app_env == "production" and "*" in origins:
            raise ValueError("Wildcard CORS origin '*' is forbidden in production.")
        return origins


@lru_cache
def get_settings() -> Settings:
    return Settings()
