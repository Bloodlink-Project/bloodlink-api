from datetime import timedelta
from typing import List
from app.core.config import configs
from app.core.exceptions import AuthError
from app.core.security import create_access_token, get_password_hash, verify_password
from app.model.enums import HospitalAccountStatus
from app.model.hospital import Hospital
from app.repository.hospital_repository import HospitalRepository
from app.schema.hospital_schema import (
    FindHospital,
    HospitalSignIn,
    HospitalSignUp,
    HospitalAuthResponse,
)
from app.services.base_service import BaseService


class HospitalAuthService(BaseService):
    def __init__(self, hospital_repository: HospitalRepository):
        self.hospital_repository = hospital_repository
        super().__init__(hospital_repository)

    def sign_in(self, sign_in_info: HospitalSignIn) -> HospitalAuthResponse:
        find_query = FindHospital(email=sign_in_info.email)
        hospitals: List[Hospital] = self.hospital_repository.read_by_options(
            find_query
        )["items"]
        if not hospitals:
            raise AuthError(detail="Incorrect email or password")
        found_hospital = hospitals[0]
        if not verify_password(sign_in_info.password, found_hospital.password):
            raise AuthError(detail="Incorrect email or password")

        setattr(found_hospital, "password", None)
        payload = {
            "id": str(found_hospital.id),
            "email": found_hospital.email,
            "name": found_hospital.name,
            "status": found_hospital.status,
        }

        token_lifespan = timedelta(minutes=configs.ACCESS_TOKEN_EXPIRE_MINUTES)
        access_token, expiration_datetime = create_access_token(payload, token_lifespan)
        return HospitalAuthResponse(
            access_token=access_token,
            expiration=expiration_datetime,
            hospital_info=found_hospital,
        )

    def sign_up(self, sign_up_info: HospitalSignUp):
        hospital = Hospital(
            **sign_up_info.dict(exclude_none=True), status=HospitalAccountStatus.PENDING
        )
        hospital.password = get_password_hash(sign_up_info.password)
        created_hospital = self.hospital_repository.create(hospital)
        delattr(created_hospital, "password")
        return created_hospital
