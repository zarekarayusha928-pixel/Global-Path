"""Idempotent seed script for safe structural & official-link reference data ONLY.

CRITICAL DATA RULE:
- NEVER seeds fabricated universities, courses, tuition fees, scholarships, deadlines,
  exam fees, or proof-of-funds thresholds as `verified`.
- Official government/exam URLs from `docs/research/official_data_sources.md` are seeded
  honestly with `verification_status='needs_review'` and `reviewed_by_id=None` until a real
  human reviewer opens each page directly and verifies it.

Usage:
    python -m app.db.seed
"""

from __future__ import annotations

from sqlalchemy import select
from sqlalchemy.orm import Session

import app.db.models  # noqa: F401
from app.core.database import SessionLocal
from app.modules.auth.models import Permission, Role, RolePermission
from app.modules.catalog.models import Country, Exam
from app.modules.provenance.models import DataSource

SYSTEM_ROLES: list[tuple[str, str, str]] = [
    ("student", "Student", "Standard authenticated learner managing private plans."),
    ("mentor", "Verified Mentor", "Peer mentor sharing lived student experience."),
    ("reviewer", "Data Reviewer", "Maintains and verifies source-linked catalog records."),
    ("moderator", "Community Moderator", "Handles content reports and safety moderation."),
    ("admin", "Administrator", "Full governance, role management, and audit access."),
]

SYSTEM_PERMISSIONS: list[tuple[str, str]] = [
    ("catalog:read_admin", "View draft/needs-review catalog entries in admin console."),
    ("catalog:write", "Create and edit draft catalog and provenance records."),
    ("provenance:verify", "Approve/verify records with required official source links."),
    ("moderation:resolve", "Resolve community and inaccurate-data reports."),
    ("mentor:verify", "Review private mentor verification proofs and approve/revoke status."),
    ("audit:read", "Read immutable admin audit logs."),
    ("roles:manage", "Assign or revoke user roles (cannot remove last admin)."),
]

ROLE_PERMISSION_MAP: dict[str, list[str]] = {
    "reviewer": ["catalog:read_admin", "catalog:write", "provenance:verify"],
    "moderator": ["moderation:resolve"],
    "admin": [code for code, _ in SYSTEM_PERMISSIONS],
}

SEED_COUNTRIES: list[dict[str, object]] = [
    {"code": "IN", "name": "India", "currency_code": "INR", "region": "South Asia", "mvp": False},
    {"code": "DE", "name": "Germany", "currency_code": "EUR", "region": "Europe", "mvp": True},
    {
        "code": "GB",
        "name": "United Kingdom",
        "currency_code": "GBP",
        "region": "Europe",
        "mvp": True,
    },
    {
        "code": "CA",
        "name": "Canada",
        "currency_code": "CAD",
        "region": "North America",
        "mvp": True,
    },
    {
        "code": "US",
        "name": "United States",
        "currency_code": "USD",
        "region": "North America",
        "mvp": True,
    },
    {"code": "AU", "name": "Australia", "currency_code": "AUD", "region": "Oceania", "mvp": True},
    {"code": "IE", "name": "Ireland", "currency_code": "EUR", "region": "Europe", "mvp": True},
]

# Official URLs only — ZERO hardcoded fees/dates; seeded honestly as `needs_review`.
SEED_OFFICIAL_SOURCES: list[dict[str, str | None]] = [
    {
        "url": "https://www.gov.uk/student-visa",
        "title": "GOV.UK — Student visa",
        "publisher_name": "UK Government",
        "source_type": "government_immigration",
        "country_code": "GB",
    },
    {
        "url": "https://www.canada.ca/en/immigration-refugees-citizenship/services/study-canada/study-permit.html",
        "title": "Canada.ca (IRCC) — Study permit",
        "publisher_name": "Immigration, Refugees and Citizenship Canada",
        "source_type": "government_immigration",
        "country_code": "CA",
    },
    {
        "url": "https://digital.diplo.de/",
        "title": "German Consular Services Portal",
        "publisher_name": "Federal Foreign Office (Germany)",
        "source_type": "government_immigration",
        "country_code": "DE",
    },
    {
        "url": "https://aps-india.de/",
        "title": "APS India — Academic Evaluation Centre",
        "publisher_name": "Academic Evaluation Centre (India)",
        "source_type": "credential_evaluation",
        "country_code": "DE",
    },
    {
        "url": "https://travel.state.gov/content/travel/en/us-visas/study/student-visa.html",
        "title": "U.S. Dept. of State — Student Visa",
        "publisher_name": "U.S. Department of State",
        "source_type": "government_immigration",
        "country_code": "US",
    },
    {
        "url": "https://immi.homeaffairs.gov.au/visas/getting-a-visa/visa-listing/student-500",
        "title": "Australia Student Visa (Subclass 500)",
        "publisher_name": "Department of Home Affairs (Australia)",
        "source_type": "government_immigration",
        "country_code": "AU",
    },
    {
        "url": "https://www.visas.inis.gov.ie/",
        "title": "Ireland AVATS Online Visa Application Facility",
        "publisher_name": "Irish Immigration Service Delivery",
        "source_type": "government_immigration",
        "country_code": "IE",
    },
    {
        "url": "https://www.ecb.europa.eu/stats/policy_and_exchange_rates/html/index.en.html",
        "title": "European Central Bank — Reference Exchange Rates",
        "publisher_name": "European Central Bank",
        "source_type": "central_bank_fx",
        "country_code": None,
    },
    {
        "url": "https://www.fbil.org.in/",
        "title": "Financial Benchmarks India — Reference Rates",
        "publisher_name": "FBIL",
        "source_type": "central_bank_fx",
        "country_code": "IN",
    },
]

# Structural exam records ONLY — official URLs, NULL fees until verified by reviewer.
SEED_EXAMS: list[dict[str, object]] = [
    {
        "code": "IELTS_ACADEMIC",
        "name": "IELTS Academic",
        "exam_type": "english_proficiency",
        "provider_name": "IELTS (British Council / IDP / Cambridge)",
        "official_url": "https://www.ielts.org/",
        "sections_schema": ["listening", "reading", "writing", "speaking"],
    },
    {
        "code": "TOEFL_IBT",
        "name": "TOEFL iBT",
        "exam_type": "english_proficiency",
        "provider_name": "ETS",
        "official_url": "https://www.ets.org/toefl",
        "sections_schema": ["reading", "listening", "speaking", "writing"],
    },
    {
        "code": "PTE_ACADEMIC",
        "name": "PTE Academic",
        "exam_type": "english_proficiency",
        "provider_name": "Pearson",
        "official_url": "https://www.pearsonpte.com/",
        "sections_schema": ["speaking_writing", "reading", "listening"],
    },
    {
        "code": "DET",
        "name": "Duolingo English Test",
        "exam_type": "english_proficiency",
        "provider_name": "Duolingo",
        "official_url": "https://englishtest.duolingo.com/",
        "sections_schema": ["literacy", "comprehension", "conversation", "production"],
    },
    {
        "code": "GRE",
        "name": "GRE General Test",
        "exam_type": "graduate_admission",
        "provider_name": "ETS",
        "official_url": "https://www.ets.org/gre",
        "sections_schema": ["verbal_reasoning", "quantitative_reasoning", "analytical_writing"],
    },
    {
        "code": "GMAT",
        "name": "GMAT",
        "exam_type": "graduate_admission",
        "provider_name": "GMAC",
        "official_url": "https://www.mba.com/",
        "sections_schema": ["quantitative", "verbal", "data_insights"],
    },
    {
        "code": "SAT",
        "name": "SAT",
        "exam_type": "undergraduate_admission",
        "provider_name": "College Board",
        "official_url": "https://satsuite.collegeboard.org/",
        "sections_schema": ["reading_and_writing", "math"],
    },
]


def seed_reference_data(session: Session) -> dict[str, int]:
    """Insert safe structural & official-link reference records idempotently."""
    counts = {"roles": 0, "permissions": 0, "countries": 0, "sources": 0, "exams": 0}

    roles_by_code: dict[str, Role] = {}
    for code, name, desc in SYSTEM_ROLES:
        existing = session.scalar(select(Role).where(Role.code == code))
        if existing is None:
            existing = Role(code=code, name=name, description=desc, is_system=True)
            session.add(existing)
            counts["roles"] += 1
        roles_by_code[code] = existing

    perms_by_code: dict[str, Permission] = {}
    for code, desc in SYSTEM_PERMISSIONS:
        existing = session.scalar(select(Permission).where(Permission.code == code))
        if existing is None:
            existing = Permission(code=code, description=desc)
            session.add(existing)
            counts["permissions"] += 1
        perms_by_code[code] = existing

    session.flush()

    for role_code, perm_codes in ROLE_PERMISSION_MAP.items():
        role = roles_by_code[role_code]
        for perm_code in perm_codes:
            perm = perms_by_code[perm_code]
            exists = session.scalar(
                select(RolePermission).where(
                    RolePermission.role_id == role.id,
                    RolePermission.permission_id == perm.id,
                )
            )
            if exists is None:
                session.add(RolePermission(role_id=role.id, permission_id=perm.id))

    for item in SEED_COUNTRIES:
        code = str(item["code"])
        if session.get(Country, code) is None:
            session.add(
                Country(
                    code=code,
                    name=str(item["name"]),
                    currency_code=str(item["currency_code"]),
                    region=str(item["region"]),
                    is_active_mvp=bool(item["mvp"]),
                )
            )
            counts["countries"] += 1

    session.flush()

    for src in SEED_OFFICIAL_SOURCES:
        existing = session.scalar(select(DataSource).where(DataSource.url == src["url"]))
        if existing is None:
            session.add(
                DataSource(
                    url=src["url"] or "",
                    title=src["title"] or "",
                    publisher_name=src["publisher_name"] or "",
                    source_type=src["source_type"] or "internal_policy",
                    country_code=src["country_code"],
                    # Honest default: never marked verified without human reviewer + check date.
                    reliability_classification="official_source",
                    verification_status="needs_review",
                    reviewed_by_id=None,
                    last_checked_at=None,
                )
            )
            counts["sources"] += 1

    for ex in SEED_EXAMS:
        code = str(ex["code"])
        if session.scalar(select(Exam).where(Exam.code == code)) is None:
            session.add(
                Exam(
                    code=code,
                    name=str(ex["name"]),
                    exam_type=str(ex["exam_type"]),
                    provider_name=str(ex["provider_name"]),
                    official_url=str(ex["official_url"]),
                    sections_schema=list(ex["sections_schema"]),  # type: ignore[arg-type]
                    official_fee_amount=None,
                    official_fee_currency=None,
                    verification_status="needs_review",
                    is_published=True,
                )
            )
            counts["exams"] += 1

    session.commit()
    return counts


def main() -> None:
    with SessionLocal() as session:
        counts = seed_reference_data(session)
    print(f"Seed complete (idempotent). Inserted: {counts}")


if __name__ == "__main__":
    main()
