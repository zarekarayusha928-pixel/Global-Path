"""Transactional email adapter for verification & reset links (never logs raw tokens)."""

from __future__ import annotations

import logging
from dataclasses import dataclass, field
from typing import Protocol

from app.core.config import get_settings

logger = logging.getLogger("globalpath.email")


@dataclass(frozen=True)
class EmailMessage:
    to_email: str
    subject: str
    purpose: str
    action_url: str
    raw_token_for_dev_tests: str = field(repr=False)


class EmailProvider(Protocol):
    def send(self, message: EmailMessage) -> None: ...


class DevOutboxEmailProvider:
    """Safe non-production adapter capturing messages in memory for tests/local dev."""

    def __init__(self) -> None:
        self.outbox: list[EmailMessage] = []

    def send(self, message: EmailMessage) -> None:
        settings = get_settings()
        if settings.app_env in {"development", "test"}:
            self.outbox.append(message)
        # Never log raw tokens, email bodies, or sensitive URL query strings.
        logger.info(
            "email_queued",
            extra={"extra_fields": {"purpose": message.purpose, "env": settings.app_env}},
        )

    def clear(self) -> None:
        self.outbox.clear()


email_provider = DevOutboxEmailProvider()
