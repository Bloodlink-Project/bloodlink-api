from uuid import UUID

from dependency_injector.wiring import Provide
from fastapi import APIRouter, Depends

from app.core.container import Container
from app.core.dependencies import get_current_super_user
from app.core.middleware import inject
from app.core.security import JWTBearer
from app.model.role import BloodbankRole
from app.schema.role_schema import FindRole, FindRoleResult, RoleUpdate
from app.schema.user_schema import User
from app.services.role_service import RoleService


router = APIRouter(prefix="/roles", tags=["roles"], dependencies=[Depends(JWTBearer())])


@router.get("", response_model=FindRoleResult)
@inject
def get_roles(
    find_query: FindRole = Depends(),
    service: RoleService = Depends(Provide[Container.role_service]),
    current_user: User = Depends(get_current_super_user),
):
    print(service)
    return service.get_list(find_query)


@router.post("", response_model=BloodbankRole)
@inject
def create_role(
    role: RoleUpdate,
    service: RoleService = Depends(Provide[Container.role_service]),
    current_user: User = Depends(get_current_super_user),
):
    return service.add(role)


@router.patch("/{id}", response_model=BloodbankRole)
@inject
def update_role(
    id: UUID,
    role_update: RoleUpdate,
    service: RoleService = Depends(Provide[Container.role_service]),
    current_user: User = Depends(get_current_super_user),
):
    return service.patch(id, role_update)


@router.delete("/{id}")
@inject
def delete_role(
    id: UUID,
    service: RoleService = Depends(Provide[Container.role_service]),
    current_user: User = Depends(get_current_super_user),
):
    service.remove_by_id(id)
