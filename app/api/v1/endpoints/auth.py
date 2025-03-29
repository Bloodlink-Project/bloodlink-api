from dependency_injector.wiring import Provide
from fastapi import APIRouter, Depends

from app.core.container import Container
from app.core.dependencies import get_current_active_user
from app.core.middleware import inject
from app.schema.auth_schema import HospitalSignUp, SignIn, SignInResponse, SignUp
from app.schema.user_schema import Donor, User
from app.services.auth_service import (
    BloodbankAuthService,
    DonorAuthService,
    HospitalAuthService,
)


router = APIRouter(
    prefix="/auth",
    tags=["Auth"],
)


@router.post("/bloodbank/sign-in", response_model=SignInResponse)
@inject
def bloodbank_sign_in(
    user_info: SignIn,
    service: BloodbankAuthService = Depends(Provide[Container.bloodbank_auth_service]),
):
    return service.sign_in(user_info)


@router.post("/hospital/sign-in", response_model=SignInResponse)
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


@router.post("/donor/sign-in", response_model=SignInResponse)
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
