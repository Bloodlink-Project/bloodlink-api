from dependency_injector.wiring import Provide, inject
from fastapi import Depends
from jose import jwt
from pydantic import ValidationError

from app.core.config import configs
from app.core.container import Container
from app.core.exceptions import AuthError
from app.core.security import ALGORITHM, JWTBearer
from app.model.enums import AccountType
from app.model.user import BloodbankUser
from app.schema.auth_schema import Payload
from app.schema.hospital_schema import Hospital
from app.services.hospital_auth_service import HospitalAuthService
from app.services.user_service import UserService


@inject
def get_current_user(
    token: str = Depends(JWTBearer()),
    bloodbank_user_service: UserService = Depends(
        Provide[Container.bloodbank_user_service]
    ),
    hospital_user_service: UserService = Depends(
        Provide[Container.hospital_user_service]
    ),
) -> BloodbankUser:
    try:
        payload = jwt.decode(token, configs.SECRET_KEY, algorithms=ALGORITHM)
        token_data = Payload(**payload)
    except (jwt.JWTError, ValidationError):
        raise AuthError(detail="Could not validate credentials")

    if token_data.account_type == AccountType.BLOODBANK:
        service = bloodbank_user_service
    elif token_data.account_type == AccountType.HOSPITAL:
        service = hospital_user_service
    else:
        raise AuthError(detail="Invalid user type")
    current_user: BloodbankUser = service.get_by_id(token_data.id)
    if not current_user:
        raise AuthError(detail="User not found")
    return current_user


def get_current_active_user(
    current_user: BloodbankUser = Depends(get_current_user),
) -> BloodbankUser:
    if not current_user.is_active:
        raise AuthError("Inactive user")
    return current_user


def get_current_user_with_no_exception(
    token: str = Depends(JWTBearer()),
    bloodbank_user_service: UserService = Depends(
        Provide[Container.bloodbank_user_service]
    ),
    hospital_user_service: UserService = Depends(
        Provide[Container.hospital_user_service]
    ),
) -> BloodbankUser:
    try:
        payload = jwt.decode(token, configs.SECRET_KEY, algorithms=ALGORITHM)
        token_data = Payload(**payload)
    except (jwt.JWTError, ValidationError):
        return None

    if token_data.account_type == AccountType.BLOODBANK:
        service = bloodbank_user_service
    elif token_data.account_type == AccountType.HOSPITAL:
        service = hospital_user_service
    else:
        raise AuthError(detail="Invalid account type")

    current_user: BloodbankUser = service.get_by_id(token_data.id)
    if not current_user:
        return None
    return current_user


def get_current_super_user(
    current_user: BloodbankUser = Depends(get_current_user),
) -> BloodbankUser:
    if not current_user.is_active:
        raise AuthError("Inactive user")
    if not current_user.is_superuser:
        raise AuthError("Permission denied")
    return current_user


@inject
def get_current_hospital(
    token: str = Depends(JWTBearer()),
    service: HospitalAuthService = Depends(Provide[Container.hospital_auth_service]),
) -> Hospital:
    try:
        payload = jwt.decode(token, configs.SECRET_KEY, algorithms=[ALGORITHM])
        hospital_id = payload.get("id")
        if not hospital_id:
            raise AuthError(detail="Invalid token")
    except (jwt.JWTError, ValidationError):
        raise AuthError(detail="Could not validate credentials")
    current_hospital: Hospital = service.get_by_id(hospital_id)
    if not current_hospital:
        raise AuthError(detail="Hospital not found")
    return current_hospital
