from dependency_injector.wiring import Provide
from fastapi import APIRouter, Depends
from app.core.container import Container

from app.core.dependencies import get_current_hospital
from app.core.middleware import inject
from app.schema.hospital_schema import HospitalSignIn, HospitalSignUp, HospitalAuthResponse, Hospital
from app.services.hospital_auth_service import HospitalAuthService

router = APIRouter(prefix="/hospital", tags=["hospital"])

@router.post("/sign-in", response_model=HospitalAuthResponse)
@inject
def hospital_sign_in(
    sign_in_info: HospitalSignIn, 
    service: HospitalAuthService = Depends(Provide[Container.hospital_auth_service])
):
    return service.sign_in(sign_in_info)

@router.post("/sign-up", response_model=Hospital)
@inject
def hospital_sign_up(
    sign_up_info: HospitalSignUp, 
    service: HospitalAuthService = Depends(Provide[Container.hospital_auth_service])
):
    return service.sign_up(sign_up_info)

@router.get("/me", response_model=Hospital)
@inject
def get_me(current_hospital: Hospital = Depends(get_current_hospital)):
    return current_hospital
