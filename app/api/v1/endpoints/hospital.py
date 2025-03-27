from uuid import UUID

from dependency_injector.wiring import Provide
from fastapi import APIRouter, Depends, status, HTTPException

from app.core.container import Container
from app.core.dependencies import get_current_super_user
from app.core.middleware import inject
from app.core.security import JWTBearer
from app.schema.hospital_schema import (
    FindHospital,
    FindHospitalResult,
    Hospital,
    HospitalUpdate,
)
from app.schema.user_schema import User
from app.services.hospital_service import HospitalService

router = APIRouter(
    prefix="/hospitals", tags=["Hospitals"], dependencies=[Depends(JWTBearer())]
)


@router.get("", response_model=FindHospitalResult)
@inject
def get_hospitals(
    find_query: FindHospital = Depends(),
    service: HospitalService = Depends(Provide[Container.hospital_service]),
    current_user: User = Depends(get_current_super_user),
):
    """Get list of hospitals"""
    return service.get_list(find_query)


@router.get("/{id}", response_model=Hospital)
@inject
def get_hospital(
    id: UUID,
    service: HospitalService = Depends(Provide[Container.hospital_service]),
    current_user: User = Depends(get_current_super_user),
):
    """Get single hospital by ID"""
    if (hospital := service.get_by_id(id)) is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Hospital not found"
        )
    return hospital


@router.get("/{id}/contact", response_model=User)
@inject
def get_hospital_contact(
    id: UUID,
    service: HospitalService = Depends(Provide[Container.hospital_service]),
    current_user: User = Depends(get_current_super_user),
):
    """Get single hospital by ID"""
    if (contact_person := service.get_contact_person(id)) is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Hospital not found"
        )
    return contact_person


@router.patch("/{id}", response_model=Hospital)
@inject
def update_hospital(
    id: UUID,
    hospital_data: HospitalUpdate,
    service: HospitalService = Depends(Provide[Container.hospital_service]),
    current_user: User = Depends(get_current_super_user),
):
    """Update hospital profile"""
    return service.patch(id, hospital_data)


@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
@inject
def delete_hospital(
    id: UUID,
    service: HospitalService = Depends(Provide[Container.hospital_service]),
    current_user: User = Depends(get_current_super_user),
):
    """Delete a hospital"""
    service.remove_by_id(id)
    return None
