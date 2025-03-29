from uuid import UUID

from dependency_injector.wiring import Provide
from fastapi import APIRouter, Depends

from app.core.container import Container
from app.core.dependencies import get_current_super_user
from app.core.middleware import inject
from app.core.security import JWTBearer
from app.schema.blood_unit_schema import (
    BloodUnit,
    BloodUnitCreate,
    BloodUnitUpdate,
    FindBloodUnit,
    FindBloodUnitResult,
)
from app.schema.user_schema import User
from app.services.blood_unit_service import BloodUnitService

router = APIRouter(
    prefix="/blood-units",
    tags=["Blood Units"],
    dependencies=[Depends(JWTBearer())],
)


@router.get("", response_model=FindBloodUnitResult)
@inject
def get_blood_units(
    find_query: FindBloodUnit = Depends(),
    service: BloodUnitService = Depends(Provide[Container.blood_unit_service]),
    current_user: User = Depends(get_current_super_user),
):
    """Get list of blood units"""
    return service.get_list(find_query)


@router.get("/{id}", response_model=BloodUnit)
@inject
def get_blood_unit(
    id: UUID,
    service: BloodUnitService = Depends(Provide[Container.blood_unit_service]),
    current_user: User = Depends(get_current_super_user),
):
    """Get a specific blood unit by ID"""
    return service.get_by_id(id)


@router.post("", response_model=BloodUnit)
@inject
def create_blood_unit(
    blood_unit: BloodUnitCreate,
    service: BloodUnitService = Depends(Provide[Container.blood_unit_service]),
    current_user: User = Depends(get_current_super_user),
):
    """Create a new blood unit"""
    return service.add(blood_unit)


@router.patch("/{id}", response_model=BloodUnit)
@inject
def update_blood_unit(
    id: UUID,
    blood_unit: BloodUnitUpdate,
    service: BloodUnitService = Depends(Provide[Container.blood_unit_service]),
    current_user: User = Depends(get_current_super_user),
):
    """Update a blood unit"""
    return service.patch(id, blood_unit)


@router.put("/{id}", response_model=BloodUnit)
@inject
def whole_update_blood_unit(
    id: UUID,
    blood_unit: BloodUnitCreate,
    service: BloodUnitService = Depends(Provide[Container.blood_unit_service]),
    current_user: User = Depends(get_current_super_user),
):
    """Update a blood unit"""
    return service.put_update(id, blood_unit)


@router.delete("/{id}", status_code=204)
@inject
def delete_blood_unit(
    id: UUID,
    service: BloodUnitService = Depends(Provide[Container.blood_unit_service]),
    current_user: User = Depends(get_current_super_user),
):
    """Delete a blood unit"""
    service.remove_by_id(id)
    return None
