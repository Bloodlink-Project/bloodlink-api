from datetime import timedelta
from typing import List

from app.core.config import configs
from app.core.exceptions import AuthError
from app.core.security import create_access_token, get_password_hash, verify_password
from app.model.enums import AccountType
from app.model.hospital import Hospital
from app.model.user import BloodbankUser, DonorUser, HospitalUser
from app.repository.hospital_repository import HospitalRepository
from app.repository.user_repository import (
    BloodbankUserRepository,
    DonorUserRepository,
    HospitalUserRepository,
)
from app.schema.auth_schema import HospitalSignUp, Payload, SignIn, SignUp
from app.schema.user_schema import FindUser
from app.services.base_service import BaseService
from app.util.hash import get_rand_hash


class BloodbankAuthService(BaseService):
    def __init__(self, user_repository: BloodbankUserRepository):
        self.user_repository = user_repository
        super().__init__(user_repository)

    def sign_in(self, sign_in_info: SignIn):
        find_user = FindUser(email__eq=sign_in_info.email)
        user: List[BloodbankUser] = self.user_repository.read_by_options(find_user)[
            "items"
        ]
        if len(user) < 1:
            raise AuthError(detail="Incorrect email or password")
        found_user = user[0]
        if not found_user.is_active:
            raise AuthError(detail="Account is not active")
        if not verify_password(sign_in_info.password, found_user.password):
            raise AuthError(detail="Incorrect email or password")
        delattr(found_user, "password")
        payload = Payload(
            id=str(found_user.id),
            email=found_user.email,
            first_name=found_user.first_name,
            last_name=found_user.last_name,
            is_superuser=found_user.is_superuser,
            account_type=AccountType.BLOODBANK,
        )

        token_lifespan = timedelta(minutes=configs.ACCESS_TOKEN_EXPIRE_MINUTES)
        access_token, expiration_datetime = create_access_token(
            payload.dict(), token_lifespan
        )
        sign_in_result = {
            "access_token": access_token,
            "expiration": expiration_datetime,
            "user_info": found_user,
        }
        return sign_in_result

    def sign_up(self, user_info: SignUp):
        user_token = get_rand_hash()
        user = BloodbankUser(
            **user_info.dict(exclude_none=True),
            is_active=True,
            is_superuser=False,
            user_token=user_token,
        )
        user.password = get_password_hash(user_info.password)
        created_user = self.user_repository.create(user)
        delattr(created_user, "password")
        return created_user


class HospitalAuthService(BaseService):
    def __init__(
        self,
        user_repository: HospitalUserRepository,
        hospital_repository: HospitalRepository,
    ):
        self.user_repository = user_repository
        self.hospital_repository = hospital_repository
        super().__init__(user_repository)

    def sign_in(self, sign_in_info: SignIn):
        find_user = FindUser(email__eq=sign_in_info.email)
        user: List[HospitalUser] = self.user_repository.read_by_options(find_user)[
            "items"
        ]
        if len(user) < 1:
            raise AuthError(detail="Incorrect email or password")
        found_user = user[0]
        if not found_user.is_active:
            raise AuthError(detail="Account is not active")
        if not verify_password(sign_in_info.password, found_user.password):
            raise AuthError(detail="Incorrect email or password")
        delattr(found_user, "password")
        payload = Payload(
            id=str(found_user.id),
            email=found_user.email,
            first_name=found_user.first_name,
            last_name=found_user.last_name,
            is_superuser=found_user.is_superuser,
            account_type=AccountType.HOSPITAL,
        )

        token_lifespan = timedelta(minutes=configs.ACCESS_TOKEN_EXPIRE_MINUTES)
        access_token, expiration_datetime = create_access_token(
            payload.dict(), token_lifespan
        )
        sign_in_result = {
            "access_token": access_token,
            "expiration": expiration_datetime,
            "user_info": found_user,
        }
        return sign_in_result

    def sign_up(self, user_info: HospitalSignUp):
        user_token = get_rand_hash()
        hospital = Hospital(
            name=user_info.hospital_name,
            location=user_info.location,
            license_document=user_info.license_document,
        )
        created_hospital = self.hospital_repository.create(hospital)
        user = HospitalUser(
            email=user_info.email,
            first_name=user_info.first_name,
            last_name=user_info.last_name,
            is_superuser=True,
            is_active=True,
            user_token=user_token,
            hospital_id=created_hospital.id,
            is_contact_person=True,
        )
        user.password = get_password_hash(user_info.password)
        created_user = self.user_repository.create(user)
        delattr(created_user, "password")
        return created_user


class DonorAuthService(BaseService):
    def __init__(self, user_repository: DonorUserRepository):
        self.user_repository = user_repository
        super().__init__(user_repository)

    def sign_in(self, sign_in_info: SignIn):
        find_user = FindUser(email__eq=sign_in_info.email)
        user: List[DonorUser] = self.user_repository.read_by_options(find_user)["items"]
        if len(user) < 1:
            raise AuthError(detail="Incorrect email or password")
        found_user = user[0]
        if not found_user.is_active:
            raise AuthError(detail="Account is not active")
        if not verify_password(sign_in_info.password, found_user.password):
            raise AuthError(detail="Incorrect email or password")
        delattr(found_user, "password")
        payload = Payload(
            id=str(found_user.id),
            email=found_user.email,
            first_name=found_user.first_name,
            last_name=found_user.last_name,
            is_superuser=False,
            account_type=AccountType.DONOR,
        )

        token_lifespan = timedelta(minutes=configs.ACCESS_TOKEN_EXPIRE_MINUTES)
        access_token, expiration_datetime = create_access_token(
            payload.dict(), token_lifespan
        )
        sign_in_result = {
            "access_token": access_token,
            "expiration": expiration_datetime,
            "user_info": found_user,
        }
        return sign_in_result

    def sign_up(self, user_info: SignUp):
        user_token = get_rand_hash()

        user = DonorUser(
            email=user_info.email,
            first_name=user_info.first_name,
            last_name=user_info.last_name,
            is_active=True,
            user_token=user_token,
            is_contact_person=True,
        )

        user.password = get_password_hash(user_info.password)
        created_user = self.user_repository.create(user)
        delattr(created_user, "password")
        return created_user
