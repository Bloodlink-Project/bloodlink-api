from uuid import UUID

from dependency_injector.wiring import Provide
from fastapi import APIRouter, Depends

from app.core.container import Container
from app.core.dependencies import get_current_super_user
from app.core.middleware import inject
from app.core.security import JWTBearer
from app.schema.role_schema import FindRole, FindRoleResult, Role, RoleUpdate
from app.schema.user_schema import User
from app.services.role_service import BloodbankRoleService, HospitalRoleService


router = APIRouter(prefix="/roles", tags=["Roles"], dependencies=[Depends(JWTBearer())])


@router.get("/bloodbank", response_model=FindRoleResult)
@inject
def get_bloodbank_roles(
    find_query: FindRole = Depends(),
    service: BloodbankRoleService = Depends(Provide[Container.bloodbank_role_service]),
    current_user: User = Depends(get_current_super_user),
):

    return service.get_list(find_query)


@router.post("/bloodbank", response_model=Role)
@inject
def create_bloodbank_role(
    role: RoleUpdate,
    service: BloodbankRoleService = Depends(Provide[Container.bloodbank_role_service]),
    current_user: User = Depends(get_current_super_user),
):
    return service.add(role)


@router.patch("/bloodbank/{id}", response_model=Role)
@inject
def update_bloodbank_role(
    id: UUID,
    role_update: RoleUpdate,
    service: BloodbankRoleService = Depends(Provide[Container.bloodbank_role_service]),
    current_user: User = Depends(get_current_super_user),
):
    return service.patch(id, role_update)


@router.delete("/bloodbank/{id}")
@inject
def delete_bloodbank_role(
    id: UUID,
    service: BloodbankRoleService = Depends(Provide[Container.bloodbank_role_service]),
    current_user: User = Depends(get_current_super_user),
):
    service.remove_by_id(id)


@router.get("/hospital", response_model=FindRoleResult)
@inject
def get_hospital_roles(
    find_query: FindRole = Depends(),
    service: HospitalRoleService = Depends(Provide[Container.hospital_role_service]),
    current_user: User = Depends(get_current_super_user),
):

    return service.get_list(find_query)


@router.post("/hospital", response_model=Role)
@inject
def create_hospital_role(
    role: RoleUpdate,
    service: HospitalRoleService = Depends(Provide[Container.hospital_role_service]),
    current_user: User = Depends(get_current_super_user),
):
    return service.add(role)


@router.patch("/hospital/{id}", response_model=Role)
@inject
def update_hospital_role(
    id: UUID,
    role_update: RoleUpdate,
    service: HospitalRoleService = Depends(Provide[Container.hospital_role_service]),
    current_user: User = Depends(get_current_super_user),
):
    return service.patch(id, role_update)


@router.delete("/hospital/{id}")
@inject
def delete_hospital_role(
    id: UUID,
    service: HospitalRoleService = Depends(Provide[Container.hospital_role_service]),
    current_user: User = Depends(get_current_super_user),
):
    service.remove_by_id(id)
