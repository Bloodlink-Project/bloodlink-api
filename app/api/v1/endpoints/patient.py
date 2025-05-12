from typing import List
from uuid import UUID

from dependency_injector.wiring import Provide
from fastapi import APIRouter, Depends

from app.core.container import Container
from app.core.dependencies import get_current_user
from app.core.middleware import inject
from app.core.security import JWTBearer
from app.schema.patient_schema import (
    FindPatient,
    FindPatientResult,
    Patient,
    PatientCreate,
    PatientUpdate,
    PatientBulkCreate,
)
from app.schema.user_schema import User
from app.services.patient_service import PatientService


router = APIRouter(
    prefix="/patients",
    tags=["Patients"],
    dependencies=[Depends(JWTBearer())],
)


@router.get("", response_model=FindPatientResult)
@inject
def get_patients(
    find_query: FindPatient = Depends(),
    service: PatientService = Depends(Provide[Container.patient_service]),
    current_user: User = Depends(get_current_user),
):
    """Get list of patients"""
    return service.get_list(find_query)


@router.get("/{id}", response_model=Patient)
@inject
def get_patient(
    id: UUID,
    service: PatientService = Depends(Provide[Container.patient_service]),
    current_user: User = Depends(get_current_user),
):
    """Get a specific patient by ID"""
    return service.get_by_id(id)


@router.post("", response_model=Patient)
@inject
def create_patient(
    patient: PatientCreate,
    service: PatientService = Depends(Provide[Container.patient_service]),
    current_user: User = Depends(get_current_user),
):
    """Create a new patient"""
    return service.add(patient)


@router.post("/bulk", response_model=List[Patient])
@inject
def bulk_create_patients(
    data: PatientBulkCreate,
    service: PatientService = Depends(Provide[Container.patient_service]),
    current_user: User = Depends(get_current_user),
):
    """Bulk create new patients"""
    return service.add_bulk(data.patients)


@router.patch("/{id}", response_model=Patient)
@inject
def update_patient(
    id: UUID,
    patient: PatientUpdate,
    service: PatientService = Depends(Provide[Container.patient_service]),
    current_user: User = Depends(get_current_user),
):
    """Update a patient"""
    return service.patch(id, patient)


@router.put("/{id}", response_model=Patient)
@inject
def whole_update_patient(
    id: UUID,
    patient: PatientCreate,
    service: PatientService = Depends(Provide[Container.patient_service]),
    current_user: User = Depends(get_current_user),
):
    """Update a patient"""
    return service.put_update(id, patient)


@router.delete("/{id}", status_code=204)
@inject
def delete_patient(
    id: UUID,
    service: PatientService = Depends(Provide[Container.patient_service]),
    current_user: User = Depends(get_current_user),
):
    """Delete a patient"""
    service.remove_by_id(id)
    return None
