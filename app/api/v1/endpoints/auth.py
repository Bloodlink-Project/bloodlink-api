from dependency_injector.wiring import Provide
from fastapi import APIRouter, Depends

from app.core.container import Container
from app.core.dependencies import get_current_active_user, get_current_super_user
from app.core.exceptions import NotFoundError
from app.core.middleware import inject
from app.core.security import JWTBearer
from app.schema.auth_schema import (
    BloodbankUserCreate,
    BloodbankUserUpdate,
    HospitalSignUp,
    RequestPasswordReset,
    ResetPassword,
    SignIn,
    BloodbankSignInResponse,
    HospitalSignInResponse,
    DonorSignInResponse,
    SignUp,
)
from app.schema.user_schema import (
    BloodbankUser,
    Donor,
    FindBloodBankUserResult,
    FindUser,
    FindUserResult,
    User,
)
from app.services.auth_service import (
    BloodbankAuthService,
    DonorAuthService,
    HospitalAuthService,
)
from app.services.user_service import UserService


router = APIRouter(
    prefix="/auth",
    tags=["Auth"],
)

bloodbank_staff_router = APIRouter(
    prefix="/bloodbank",
    tags=["Bloodbank Staff"],
    dependencies=[Depends(JWTBearer())],
)


@bloodbank_staff_router.post("/staff", response_model=User)
@inject
def add_bloodbank_staff(
    user_info: BloodbankUserCreate,
    service: BloodbankAuthService = Depends(Provide[Container.bloodbank_auth_service]),
    current_user: User = Depends(get_current_super_user),
):
    return service.add_staff(user_info)


@bloodbank_staff_router.get("/staff", response_model=FindBloodBankUserResult)
@inject
def get_bloodbank_staff_list(
    find_user: FindUser = Depends(),
    service: UserService = Depends(Provide[Container.bloodbank_user_service]),
    current_user: User = Depends(get_current_super_user),
):
    return service.get_list(find_user)


@bloodbank_staff_router.get("/staff/{staff_id}", response_model=BloodbankUser)
@inject
def get_bloodbank_staff(
    staff_id: str,
    service: UserService = Depends(Provide[Container.bloodbank_user_service]),
    current_user: User = Depends(get_current_super_user),
):
    return service.get_by_id(staff_id)


@bloodbank_staff_router.patch("/staff/{staff_id}", response_model=User)
@inject
def update_bloodbank_staff(
    staff_id: str,
    user_info: BloodbankUserUpdate,
    service: UserService = Depends(Provide[Container.bloodbank_user_service]),
    current_user: User = Depends(get_current_super_user),
):
    return service.patch(staff_id, user_info)


@bloodbank_staff_router.delete("/staff/{staff_id}")
@inject
def remove_bloodbank_staff(
    staff_id: str,
    service: UserService = Depends(Provide[Container.bloodbank_user_service]),
    current_user: User = Depends(get_current_super_user),
):
    return service.remove_by_id(staff_id)


@router.post("/{user_type}/reset-password")
@inject
def reset_password(
    user_type: str,
    user_info: RequestPasswordReset,
    d_service: DonorAuthService = Depends(Provide[Container.donor_auth_service]),
    h_service: BloodbankAuthService = Depends(Provide[Container.hospital_auth_service]),
    b_service: BloodbankAuthService = Depends(
        Provide[Container.bloodbank_auth_service]
    ),
):
    if user_type == "donor":
        return d_service.reset_password(user_info, "donor")
    if user_type == "hospital":
        return h_service.reset_password(user_info, "hospital")
    if user_type == "bloodbank":
        return b_service.reset_password(user_info, "bloodbank")

    raise NotFoundError()


@router.post("/{user_type}/confirm-reset-password")
@inject
def confirm_reset_password(
    user_type: str,
    user_info: ResetPassword,
    d_service: DonorAuthService = Depends(Provide[Container.donor_auth_service]),
    h_service: BloodbankAuthService = Depends(Provide[Container.hospital_auth_service]),
    b_service: BloodbankAuthService = Depends(
        Provide[Container.bloodbank_auth_service]
    ),
):
    if user_type == "donor":
        return d_service.verify_password_reset_token(user_info)
    if user_type == "hospital":
        return h_service.verify_password_reset_token(user_info)
    if user_type == "bloodbank":
        return b_service.verify_password_reset_token(user_info)

    raise NotFoundError()


@router.post("/bloodbank/sign-in", response_model=BloodbankSignInResponse)
@inject
def bloodbank_sign_in(
    user_info: SignIn,
    service: BloodbankAuthService = Depends(Provide[Container.bloodbank_auth_service]),
):
    return service.sign_in(user_info)


@router.post("/hospital/sign-in", response_model=HospitalSignInResponse)
@inject
def hospital_sign_in(
    user_info: SignIn,
    service: HospitalAuthService = Depends(Provide[Container.hospital_auth_service]),
):
    return service.sign_in(user_info)


@router.post("/hospital/sign-up", response_model=User)
@inject
def hospital_sign_up(
    user_info: HospitalSignUp,
    service: HospitalAuthService = Depends(Provide[Container.hospital_auth_service]),
):
    return service.sign_up(user_info)


@router.post("/donor/sign-in", response_model=DonorSignInResponse)
@inject
def donor_sign_in(
    user_info: SignIn,
    service: DonorAuthService = Depends(Provide[Container.donor_auth_service]),
):
    return service.sign_in(user_info)


@router.post("/donor/sign-up", response_model=Donor)
@inject
def donor_sign_up(
    user_info: SignUp,
    service: DonorAuthService = Depends(Provide[Container.donor_auth_service]),
):
    return service.sign_up(user_info)


@router.get("/me", response_model=User)
@inject
def get_me(current_user: User = Depends(get_current_active_user)):
    return current_user
