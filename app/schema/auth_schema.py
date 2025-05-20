from datetime import datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict
from app.model.enums import AccountType
from app.model.user import DonorUser
from app.schema.user_schema import BloodbankUser, HospitalUser, User


class SignIn(BaseModel):
    email: str
    password: str


class SignUp(BaseModel):
    email: str
    password: str
    first_name: str
    last_name: str


class HospitalSignUp(BaseModel):
    email: str
    password: str
    first_name: str
    last_name: str
    hospital_name: str
    location: str
    license_document: Optional[str]


class Payload(BaseModel):
    id: str
    email: str
    first_name: str
    last_name: str
    is_superuser: bool
    account_type: AccountType


class SignInResponse(BaseModel):
    access_token: str
    expiration: datetime

    model_config = ConfigDict(from_attributes=True)


class DonorSignInResponse(SignInResponse):
    user_info: DonorUser

    model_config = ConfigDict(from_attributes=True)


class HospitalSignInResponse(SignInResponse):
    user_info: HospitalUser

    model_config = ConfigDict(from_attributes=True)


class BloodbankSignInResponse(SignInResponse):
    user_info: BloodbankUser

    model_config = ConfigDict(from_attributes=True)


class RequestPasswordReset(BaseModel):
    email: str


class ResetPassword(BaseModel):
    email: str
    password: str
    token: str


class BloodbankUserCreate(BaseModel):
    email: str
    first_name: str
    last_name: str
    is_superuser: bool = False
    is_active: bool = True
    gender: Optional[str] = None
    date_of_birth: Optional[datetime] = None
    phone_number: Optional[str] = None
    role_id: Optional[str] = None
    region_id: Optional[str] = None
    collection_center_id: Optional[str] = None


class BloodbankUserUpdate(BaseModel):
    email: Optional[str] = None
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    is_superuser: Optional[bool] = None
    is_active: Optional[bool] = None
    gender: Optional[str] = None
    date_of_birth: Optional[datetime] = None
    phone_number: Optional[str] = None
    role_id: Optional[str] = None
    region_id: Optional[str] = None
    collection_center_id: Optional[str] = None
