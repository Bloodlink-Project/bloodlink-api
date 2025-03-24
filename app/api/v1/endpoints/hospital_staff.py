from uuid import UUID

from dependency_injector.wiring import Provide
from fastapi import APIRouter, Depends, status

from app.core.container import Container
from app.core.dependencies import get_current_super_user
from app.core.middleware import inject
from app.core.security import JWTBearer
from app.schema.hospital_schema import (
    Hospital,
    HospitalUpdate,
)
from app.schema.user_schema import FindUserResult, User
from app.services.hospital_service import HospitalService

router = APIRouter(
    prefix="/hospitals", tags=["Hospitals Staff"], dependencies=[Depends(JWTBearer())]
)


@router.get("/{id}/staff", response_model=FindUserResult)
@inject
def get_hospital_staff(
    id: UUID,
    service: HospitalService = Depends(Provide[Container.hospital_service]),
    current_user: User = Depends(get_current_super_user),
):
    """Get list of hospitals"""
    return service.get_staff(id)


@router.post("/{id}/staff", response_model=Hospital)
@inject
def add_hospital_staff(
    id: UUID,
    hospital_data: HospitalUpdate,
    service: HospitalService = Depends(Provide[Container.hospital_service]),
    current_user: User = Depends(get_current_super_user),
):
    """Update hospital profile"""
    return service.patch(id, hospital_data)


@router.patch("/{id}/staff/{staff_id}/activate", status_code=status.HTTP_204_NO_CONTENT)
@inject
def activate_hospital_staff(
    staff_id: UUID,
    service: HospitalService = Depends(Provide[Container.hospital_service]),
    current_user: User = Depends(get_current_super_user),
):
    """Activate a hospital staff"""
    service.activate_staff(staff_id)
    return None


@router.patch(
    "/{id}/staff/{staff_id}/deactivate", status_code=status.HTTP_204_NO_CONTENT
)
@inject
def deactivate_hospital_staff(
    staff_id: UUID,
    service: HospitalService = Depends(Provide[Container.hospital_service]),
    current_user: User = Depends(get_current_super_user),
):
    """Deactivate a hospital staff"""
    service.activate_staff(staff_id)
    return None


@router.delete("/{id}/staff/{staff_id}", status_code=status.HTTP_204_NO_CONTENT)
@inject
def remove_hospital_staff(
    staff_id: UUID,
    service: HospitalService = Depends(Provide[Container.hospital_service]),
    current_user: User = Depends(get_current_super_user),
):
    """Delete a hospital staff"""
    service.remove_staff(staff_id)
    return None
