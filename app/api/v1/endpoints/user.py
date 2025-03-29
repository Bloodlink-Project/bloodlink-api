from uuid import UUID

from dependency_injector.wiring import Provide
from fastapi import APIRouter, Depends

from app.core.container import Container
from app.core.dependencies import get_current_super_user
from app.core.middleware import inject
from app.core.security import JWTBearer
from app.schema.base_schema import Blank
from app.schema.user_schema import Donor, FindUser, FindDonorResult, UpsertDonor, User
from app.services.auth_service import DonorAuthService
from app.services.user_service import UserService

router = APIRouter(
    prefix="/donors", tags=["Donors"], dependencies=[Depends(JWTBearer())]
)


@router.get("", response_model=FindDonorResult)
@inject
def get_user_list(
    find_query: FindUser = Depends(),
    service: UserService = Depends(Provide[Container.donor_user_service]),
    current_user: User = Depends(get_current_super_user),
):
    return service.get_list(find_query)


@router.get("/{user_id}", response_model=Donor)
@inject
def get_user(
    user_id: UUID,
    service: UserService = Depends(Provide[Container.donor_user_service]),
    current_user: User = Depends(get_current_super_user),
):
    return service.get_by_id(user_id)


@router.post("", response_model=User)
@inject
def create_user(
    user: UpsertDonor,
    service: DonorAuthService = Depends(Provide[Container.donor_auth_service]),
    current_user: User = Depends(get_current_super_user),
):
    return service.sign_up(user)


@router.patch("/{user_id}", response_model=Donor)
@inject
def update_user(
    user_id: UUID,
    user: UpsertDonor,
    service: UserService = Depends(Provide[Container.donor_user_service]),
    current_user: User = Depends(get_current_super_user),
):
    return service.patch(user_id, user)


@router.delete("/{user_id}")
@inject
def delete_user(
    user_id: UUID,
    service: UserService = Depends(Provide[Container.donor_user_service]),
    current_user: User = Depends(get_current_super_user),
):
    return service.remove_by_id(user_id)
