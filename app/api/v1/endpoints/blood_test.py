from uuid import UUID

from dependency_injector.wiring import Provide
from fastapi import APIRouter, Depends

from app.core.container import Container
from app.core.dependencies import get_current_super_user
from app.core.middleware import inject
from app.core.security import JWTBearer
from app.schema.blood_test_schema import (
    BloodTestType,
    BloodTestTypeCreate,
    BloodTestTypeUpdate,
    FindBloodTestType,
    FindBloodTestTypeResult,
)
from app.schema.user_schema import User
from app.services.blood_test_service import BloodTestTypeService

router = APIRouter(
    prefix="/blood-test",
    tags=["Blood Test Types"],
    dependencies=[Depends(JWTBearer())],
)


@router.get("/types", response_model=FindBloodTestTypeResult)
@inject
def get_blood_test_types(
    find_query: FindBloodTestType = Depends(),
    service: BloodTestTypeService = Depends(Provide[Container.blood_test_type_service]),
    current_user: User = Depends(get_current_super_user),
):
    """Get list of blood test types"""
    return service.get_list(find_query)


@router.get("/types/{id}", response_model=BloodTestType)
@inject
def get_blood_test_type(
    id: UUID,
    service: BloodTestTypeService = Depends(Provide[Container.blood_test_type_service]),
    current_user: User = Depends(get_current_super_user),
):
    """Get a specific blood test type by ID"""
    return service.get_by_id(id)


@router.post("/types", response_model=BloodTestType)
@inject
def create_blood_test_type(
    blood_test_type: BloodTestTypeCreate,
    service: BloodTestTypeService = Depends(Provide[Container.blood_test_type_service]),
    current_user: User = Depends(get_current_super_user),
):
    """Create a new blood test type"""
    return service.add(blood_test_type)


@router.patch("/types/{id}", response_model=BloodTestType)
@inject
def update_blood_test_type(
    id: UUID,
    blood_test_type: BloodTestTypeUpdate,
    service: BloodTestTypeService = Depends(Provide[Container.blood_test_type_service]),
    current_user: User = Depends(get_current_super_user),
):
    """Update a blood test type"""
    return service.patch(id, blood_test_type)


@router.delete("/types/{id}", status_code=204)
@inject
def delete_blood_test_type(
    id: UUID,
    service: BloodTestTypeService = Depends(Provide[Container.blood_test_type_service]),
    current_user: User = Depends(get_current_super_user),
):
    """Delete a blood test type"""
    service.remove_by_id(id)
    return None
