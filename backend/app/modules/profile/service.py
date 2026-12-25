"""Student profile domain service — strictly scoped to authenticated owner."""

from __future__ import annotations

import uuid

from fastapi import HTTPException, status
from sqlalchemy import delete, select
from sqlalchemy.orm import Session

from app.core.db_types import DEFAULT_NOTIFICATION_PREFERENCES, DEFAULT_PRIVACY_SETTINGS
from app.core.permissions import load_user_roles
from app.core.security import utc_now
from app.modules.auth.models import User
from app.modules.catalog.models import Country
from app.modules.profile.models import AcademicRecord, StudentPreferredCountry, StudentProfile
from app.modules.profile.schemas import (
    AcademicRecordCreateRequest,
    AcademicRecordDTO,
    AcademicRecordUpdateRequest,
    CountryOptionDTO,
    NotificationPreferencesDTO,
    PrivacySettingsDTO,
    ProfileUpdateRequest,
    StudentProfileDTO,
)


def _dec_str(value) -> str | None:
    return str(value) if value is not None else None


def _get_or_create_profile(db: Session, user_id: uuid.UUID) -> StudentProfile:
    profile = db.get(StudentProfile, user_id)
    if profile is None:
        profile = StudentProfile(
            user_id=user_id,
            preferred_currency="INR",
            privacy_settings=dict(DEFAULT_PRIVACY_SETTINGS),
            notification_preferences=dict(DEFAULT_NOTIFICATION_PREFERENCES),
        )
        db.add(profile)
        db.flush()
    return profile


def _to_academic_dto(rec: AcademicRecord) -> AcademicRecordDTO:
    return AcademicRecordDTO(
        id=rec.id,
        record_type=rec.record_type,
        degree_name=rec.degree_name,
        institution_name=rec.institution_name,
        field_of_study=rec.field_of_study,
        country_code=rec.country_code,
        duration_years=_dec_str(rec.duration_years),
        completion_year=rec.completion_year,
        grading_scale=rec.grading_scale,
        score_value=_dec_str(rec.score_value),
        score_max=_dec_str(rec.score_max),
        backlogs_count=rec.backlogs_count,
        is_primary=rec.is_primary,
        is_private=rec.is_private,
    )


def get_own_profile(db: Session, user: User) -> StudentProfileDTO:
    profile = _get_or_create_profile(db, user.id)
    pref_rows = db.scalars(
        select(StudentPreferredCountry)
        .where(StudentPreferredCountry.user_id == user.id)
        .order_by(StudentPreferredCountry.priority_rank.asc())
    ).all()
    academics = db.scalars(
        select(AcademicRecord)
        .where(AcademicRecord.user_id == user.id)
        .order_by(AcademicRecord.is_primary.desc(), AcademicRecord.created_at.desc())
    ).all()
    db.commit()

    privacy_raw = {**DEFAULT_PRIVACY_SETTINGS, **(profile.privacy_settings or {})}
    notif_raw = {**DEFAULT_NOTIFICATION_PREFERENCES, **(profile.notification_preferences or {})}

    return StudentProfileDTO(
        user_id=user.id,
        email=user.email,
        is_email_verified=user.is_email_verified,
        roles=sorted(load_user_roles(db, user.id)),
        display_name=profile.display_name,
        phone_number=profile.phone_number,
        current_education_level=profile.current_education_level,
        preferred_currency=profile.preferred_currency,
        home_country_code=profile.home_country_code,
        intended_degree_level=profile.intended_degree_level,
        intended_subject=profile.intended_subject,
        target_intake_term=profile.target_intake_term,
        target_intake_year=profile.target_intake_year,
        approx_budget_amount=_dec_str(profile.approx_budget_amount),
        approx_budget_max_amount=_dec_str(profile.approx_budget_max_amount),
        approx_budget_currency=profile.approx_budget_currency,
        english_exam_status=profile.english_exam_status,
        application_progress_stage=profile.application_progress_stage,
        preferred_country_codes=[row.country_code for row in pref_rows],
        privacy_settings=PrivacySettingsDTO(**privacy_raw),
        notification_preferences=NotificationPreferencesDTO(**notif_raw),
        academic_records=[_to_academic_dto(rec) for rec in academics],
        onboarding_completed_at=profile.onboarding_completed_at,
        updated_at=profile.updated_at,
    )


def _validate_country_codes(db: Session, codes: list[str]) -> None:
    if not codes:
        return
    found = set(db.scalars(select(Country.code).where(Country.code.in_(codes))).all())
    missing = [code for code in codes if code not in found]
    if missing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Unsupported country code(s): {', '.join(missing)}.",
        )


def update_own_profile(
    db: Session,
    user: User,
    payload: ProfileUpdateRequest,
) -> StudentProfileDTO:
    profile = _get_or_create_profile(db, user.id)

    codes_to_check = list(payload.preferred_country_codes)
    if payload.home_country_code:
        codes_to_check.append(payload.home_country_code)
    _validate_country_codes(db, list(set(codes_to_check)))

    profile.display_name = payload.display_name
    profile.phone_number = payload.phone_number
    profile.current_education_level = payload.current_education_level
    profile.preferred_currency = payload.preferred_currency
    profile.home_country_code = payload.home_country_code
    profile.intended_degree_level = payload.intended_degree_level
    profile.intended_subject = payload.intended_subject
    profile.target_intake_term = payload.target_intake_term
    profile.target_intake_year = payload.target_intake_year
    profile.approx_budget_amount = payload.approx_budget_amount
    profile.approx_budget_max_amount = payload.approx_budget_max_amount
    profile.approx_budget_currency = payload.approx_budget_currency
    profile.english_exam_status = payload.english_exam_status
    profile.application_progress_stage = payload.application_progress_stage

    if payload.complete_onboarding and profile.onboarding_completed_at is None:
        profile.onboarding_completed_at = utc_now()

    db.execute(delete(StudentPreferredCountry).where(StudentPreferredCountry.user_id == user.id))
    for rank, code in enumerate(payload.preferred_country_codes, start=1):
        db.add(
            StudentPreferredCountry(
                user_id=user.id,
                country_code=code,
                priority_rank=rank,
            )
        )

    db.commit()
    return get_own_profile(db, user)


def update_privacy_settings(
    db: Session,
    user: User,
    privacy: PrivacySettingsDTO,
) -> PrivacySettingsDTO:
    profile = _get_or_create_profile(db, user.id)
    profile.privacy_settings = privacy.model_dump()
    db.commit()
    return privacy


def add_academic_record(
    db: Session,
    user: User,
    payload: AcademicRecordCreateRequest,
) -> AcademicRecordDTO:
    if payload.country_code:
        _validate_country_codes(db, [payload.country_code])
    rec = AcademicRecord(
        user_id=user.id,
        record_type=payload.record_type,
        degree_name=payload.degree_name.strip(),
        institution_name=payload.institution_name.strip() if payload.institution_name else None,
        field_of_study=payload.field_of_study.strip() if payload.field_of_study else None,
        country_code=payload.country_code,
        duration_years=payload.duration_years,
        completion_year=payload.completion_year,
        grading_scale=payload.grading_scale.strip() if payload.grading_scale else None,
        score_value=payload.score_value,
        score_max=payload.score_max,
        backlogs_count=payload.backlogs_count,
        is_primary=payload.is_primary,
        is_private=payload.is_private,
    )
    db.add(rec)
    db.commit()
    db.refresh(rec)
    return _to_academic_dto(rec)


def _get_owned_academic_record(
    db: Session,
    user_id: uuid.UUID,
    record_id: uuid.UUID,
) -> AcademicRecord:
    # Ownership filter inside SQL prevents IDOR & avoids leaking whether another ID exists.
    rec = db.scalar(
        select(AcademicRecord).where(
            AcademicRecord.id == record_id,
            AcademicRecord.user_id == user_id,
        )
    )
    if rec is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Academic record not found.",
        )
    return rec


def update_academic_record(
    db: Session,
    user: User,
    record_id: uuid.UUID,
    payload: AcademicRecordUpdateRequest,
) -> AcademicRecordDTO:
    rec = _get_owned_academic_record(db, user.id, record_id)
    updates = payload.model_dump(exclude_unset=True)
    if updates.get("country_code"):
        _validate_country_codes(db, [updates["country_code"]])
    for field_name, val in updates.items():
        setattr(rec, field_name, val)

    if (
        rec.score_value is not None
        and rec.score_max is not None
        and rec.score_value > rec.score_max
    ):
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="Score value cannot exceed the maximum scale value.",
        )

    db.commit()
    db.refresh(rec)
    return _to_academic_dto(rec)


def delete_academic_record(db: Session, user: User, record_id: uuid.UUID) -> None:
    rec = _get_owned_academic_record(db, user.id, record_id)
    db.delete(rec)
    db.commit()


def list_country_options(db: Session) -> list[CountryOptionDTO]:
    rows = db.scalars(
        select(Country).order_by(Country.is_active_mvp.desc(), Country.name.asc())
    ).all()
    return [
        CountryOptionDTO(
            code=row.code,
            name=row.name,
            currency_code=row.currency_code,
            is_active_mvp=row.is_active_mvp,
        )
        for row in rows
    ]
