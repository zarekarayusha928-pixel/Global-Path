"""Student profile & privacy REST router (/api/v1/profile)."""

from __future__ import annotations

import uuid

from fastapi import APIRouter, Depends, Response, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.permissions import AuthContext, require_auth, require_csrf
from app.modules.profile.schemas import (
    AcademicRecordCreateRequest,
    AcademicRecordDTO,
    AcademicRecordUpdateRequest,
    CountryOptionDTO,
    PrivacySettingsDTO,
    ProfileUpdateRequest,
    StudentProfileDTO,
)
from app.modules.profile.service import (
    add_academic_record,
    delete_academic_record,
    get_own_profile,
    list_country_options,
    update_academic_record,
    update_own_profile,
    update_privacy_settings,
)

router = APIRouter(prefix="/profile", tags=["profile"])


@router.get("/countries", response_model=list[CountryOptionDTO])
def get_country_options(db: Session = Depends(get_db)) -> list[CountryOptionDTO]:  # noqa: B008
    return list_country_options(db)


@router.get("", response_model=StudentProfileDTO)
def read_profile(
    auth: AuthContext = Depends(require_auth),  # noqa: B008
    db: Session = Depends(get_db),  # noqa: B008
) -> StudentProfileDTO:
    return get_own_profile(db, auth.user)


@router.put("", response_model=StudentProfileDTO)
def save_profile(
    payload: ProfileUpdateRequest,
    auth: AuthContext = Depends(require_csrf),  # noqa: B008
    db: Session = Depends(get_db),  # noqa: B008
) -> StudentProfileDTO:
    return update_own_profile(db, auth.user, payload)


@router.patch("/privacy", response_model=PrivacySettingsDTO)
def save_privacy_settings(
    payload: PrivacySettingsDTO,
    auth: AuthContext = Depends(require_csrf),  # noqa: B008
    db: Session = Depends(get_db),  # noqa: B008
) -> PrivacySettingsDTO:
    return update_privacy_settings(db, auth.user, payload)


@router.post("/academics", response_model=AcademicRecordDTO, status_code=status.HTTP_201_CREATED)
def create_academic_record(
    payload: AcademicRecordCreateRequest,
    auth: AuthContext = Depends(require_csrf),  # noqa: B008
    db: Session = Depends(get_db),  # noqa: B008
) -> AcademicRecordDTO:
    return add_academic_record(db, auth.user, payload)


@router.patch("/academics/{record_id}", response_model=AcademicRecordDTO)
def patch_academic_record(
    record_id: uuid.UUID,
    payload: AcademicRecordUpdateRequest,
    auth: AuthContext = Depends(require_csrf),  # noqa: B008
    db: Session = Depends(get_db),  # noqa: B008
) -> AcademicRecordDTO:
    return update_academic_record(db, auth.user, record_id, payload)


@router.delete("/academics/{record_id}", status_code=status.HTTP_204_NO_CONTENT)
def remove_academic_record(
    record_id: uuid.UUID,
    auth: AuthContext = Depends(require_csrf),  # noqa: B008
    db: Session = Depends(get_db),  # noqa: B008
) -> Response:
    delete_academic_record(db, auth.user, record_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
