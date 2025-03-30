from uuid import UUID

from dependency_injector.wiring import Provide
from fastapi import APIRouter, Depends

from app.core.container import Container
from app.core.dependencies import get_current_super_user
from app.core.middleware import inject
from app.core.security import JWTBearer
from app.schema.role_schema import (
    FindRole,
    FindHospitalRole,
    FindRoleResult,
    Role,
    RoleCreate,
    RoleUpdate,
    HospitalRole,
    HospitalRoleCreate,
    FindHospitalRoleResult,
)
from app.schema.user_schema import User
from app.services.role_service import BloodbankRoleService, HospitalRoleService


router = APIRouter(prefix="", tags=["Roles"], dependencies=[Depends(JWTBearer())])


@router.get("/bloodbank-roles", response_model=FindRoleResult)
@inject
def get_bloodbank_roles(
    find_query: FindRole = Depends(),
    service: BloodbankRoleService = Depends(Provide[Container.bloodbank_role_service]),
    current_user: User = Depends(get_current_super_user),
):

    return service.get_list(find_query)


@router.post("/bloodbank-roles", response_model=Role)
@inject
def create_bloodbank_role(
    role: RoleCreate,
    service: BloodbankRoleService = Depends(Provide[Container.bloodbank_role_service]),
    current_user: User = Depends(get_current_super_user),
):
    return service.add(role)


@router.get("/bloodbank-roles/{id}", response_model=Role)
@inject
def get_bloodbank_role(
    id: UUID,
    service: BloodbankRoleService = Depends(Provide[Container.bloodbank_role_service]),
    current_user: User = Depends(get_current_super_user),
):
    return service.get_by_id(id)


@router.patch("/bloodbank-roles/{id}", response_model=Role)
@inject
def update_bloodbank_role(
    id: UUID,
    role_update: RoleUpdate,
    service: BloodbankRoleService = Depends(Provide[Container.bloodbank_role_service]),
    current_user: User = Depends(get_current_super_user),
):
    return service.patch(id, role_update)


@router.delete("/bloodbank-roles/{id}")
@inject
def delete_bloodbank_role(
    id: UUID,
    service: BloodbankRoleService = Depends(Provide[Container.bloodbank_role_service]),
    current_user: User = Depends(get_current_super_user),
):
    service.remove_by_id(id)


@router.get("/hospitals/{hospital_id}/roles", response_model=FindHospitalRoleResult)
@inject
def get_hospital_roles(
    hospital_id: UUID,
    find_query: FindHospitalRole = Depends(),
    service: HospitalRoleService = Depends(Provide[Container.hospital_role_service]),
    current_user: User = Depends(get_current_super_user),
):
    find_query.hospital_id__eq = hospital_id
    return service.get_list(find_query)


@router.get("/hospital-roles/{id}", response_model=HospitalRole)
@inject
def get_hospital_role(
    id: UUID,
    service: HospitalRoleService = Depends(Provide[Container.hospital_role_service]),
    current_user: User = Depends(get_current_super_user),
):
    return service.get_by_id(id)


@router.post("/hospital-roles", response_model=HospitalRole)
@inject
def create_hospital_role(
    role: HospitalRoleCreate,
    service: HospitalRoleService = Depends(Provide[Container.hospital_role_service]),
    current_user: User = Depends(get_current_super_user),
):
    return service.add(role)


@router.patch("/hospital-roles/{id}", response_model=RoleUpdate)
@inject
def update_hospital_role(
    id: UUID,
    role_update: RoleUpdate,
    service: HospitalRoleService = Depends(Provide[Container.hospital_role_service]),
    current_user: User = Depends(get_current_super_user),
):
    return service.patch(id, role_update)


@router.delete("/hospital-roles/{id}")
@inject
def delete_hospital_role(
    id: UUID,
    service: HospitalRoleService = Depends(Provide[Container.hospital_role_service]),
    current_user: User = Depends(get_current_super_user),
):
    service.remove_by_id(id)
