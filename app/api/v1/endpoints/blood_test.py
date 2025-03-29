from uuid import UUID

from dependency_injector.wiring import Provide
from fastapi import APIRouter, Depends

from app.core.container import Container
from app.core.dependencies import get_current_super_user
from app.core.middleware import inject
from app.core.security import JWTBearer
from app.schema.blood_test_schema import (
    BloodTest,
    BloodTestCreate,
    BloodTestUpdate,
    FindBloodTest,
    FindBloodTestResult,
    BloodTestType,
    BloodTestTypeCreate,
    BloodTestTypeUpdate,
    FindBloodTestType,
    FindBloodTestTypeResult,
)
from app.schema.user_schema import User
from app.services.blood_test_service import BloodTestService, BloodTestTypeService

blood_test_router = APIRouter(
    prefix="/blood-tests",
    tags=["Blood Tests"],
    dependencies=[Depends(JWTBearer())],
)
blood_test_type_router = APIRouter(
    prefix="/blood-test-types",
    tags=["Blood Tests"],
    dependencies=[Depends(JWTBearer())],
)


# Blood Test Type endpoints
@blood_test_type_router.get("", response_model=FindBloodTestTypeResult)
@inject
def get_blood_test_types(
    find_query: FindBloodTestType = Depends(),
    service: BloodTestTypeService = Depends(Provide[Container.blood_test_type_service]),
    current_user: User = Depends(get_current_super_user),
):
    """Get list of blood test types"""
    return service.get_list(find_query)


@blood_test_type_router.get("/{id}", response_model=BloodTestType)
@inject
def get_blood_test_type(
    id: UUID,
    service: BloodTestTypeService = Depends(Provide[Container.blood_test_type_service]),
    current_user: User = Depends(get_current_super_user),
):
    """Get a specific blood test type by ID"""
    return service.get_by_id(id)


@blood_test_type_router.post("", response_model=BloodTestType)
@inject
def create_blood_test_type(
    blood_test_type: BloodTestTypeCreate,
    service: BloodTestTypeService = Depends(Provide[Container.blood_test_type_service]),
    current_user: User = Depends(get_current_super_user),
):
    """Create a new blood test type"""
    return service.add(blood_test_type)


@blood_test_type_router.patch("/{id}", response_model=BloodTestType)
@inject
def update_blood_test_type(
    id: UUID,
    blood_test_type: BloodTestTypeUpdate,
    service: BloodTestTypeService = Depends(Provide[Container.blood_test_type_service]),
    current_user: User = Depends(get_current_super_user),
):
    """Update a blood test type"""
    return service.patch(id, blood_test_type)


@blood_test_type_router.delete("/{id}", status_code=204)
@inject
def delete_blood_test_type(
    id: UUID,
    service: BloodTestTypeService = Depends(Provide[Container.blood_test_type_service]),
    current_user: User = Depends(get_current_super_user),
):
    """Delete a blood test type"""
    service.remove_by_id(id)
    return None


# Blood Test endpoints
@blood_test_router.get("", response_model=FindBloodTestResult)
@inject
def get_blood_tests(
    find_query: FindBloodTest = Depends(),
    service: BloodTestService = Depends(Provide[Container.blood_test_service]),
    current_user: User = Depends(get_current_super_user),
):
    """Get list of blood tests"""
    return service.get_list(find_query)


@blood_test_router.get("/{id}", response_model=BloodTest)
@inject
def get_blood_test(
    id: UUID,
    service: BloodTestService = Depends(Provide[Container.blood_test_service]),
    current_user: User = Depends(get_current_super_user),
):
    """Get a specific blood test by ID"""
    return service.get_by_id(id)


@blood_test_router.post("", response_model=BloodTest)
@inject
def create_blood_test(
    blood_test: BloodTestCreate,
    service: BloodTestService = Depends(Provide[Container.blood_test_service]),
    current_user: User = Depends(get_current_super_user),
):
    """Create a new blood test"""
    return service.add(blood_test)


@blood_test_router.patch("/{id}", response_model=BloodTest)
@inject
def update_blood_test(
    id: UUID,
    blood_test: BloodTestUpdate,
    service: BloodTestService = Depends(Provide[Container.blood_test_service]),
    current_user: User = Depends(get_current_super_user),
):
    """Update a blood test"""
    return service.patch(id, blood_test)


@blood_test_router.delete("/{id}", status_code=204)
@inject
def delete_blood_test(
    id: UUID,
    service: BloodTestService = Depends(Provide[Container.blood_test_service]),
    current_user: User = Depends(get_current_super_user),
):
    """Delete a blood test"""
    service.remove_by_id(id)
    return None
