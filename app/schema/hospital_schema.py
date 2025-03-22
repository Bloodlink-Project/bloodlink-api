from datetime import datetime
from typing import Optional
from pydantic import BaseModel, EmailStr, Field, ConfigDict
from app.model.enums import HospitalAccountStatus
from app.schema.base_schema import FindBase, ModelBaseInfo


class BaseHospital(BaseModel):
    name: str | None = Field(default=None, max_length=255)
    email: EmailStr
    license_document: str | None = Field(default=None, max_length=500)
    location: str | None = Field(default=None, max_length=255)
    status: HospitalAccountStatus = HospitalAccountStatus.PENDING

    model_config = ConfigDict(from_attributes=True)


class Hospital(ModelBaseInfo, BaseHospital):
    pass


class HospitalSignIn(BaseModel):
    email: EmailStr
    password: str


class HospitalSignUp(BaseModel):
    name: str = Field(..., max_length=255)
    email: EmailStr
    password: str


class HospitalAuthResponse(BaseModel):
    access_token: str
    expiration: datetime
    hospital_info: Hospital

    model_config = ConfigDict(from_attributes=True)


class FindHospital(FindBase, BaseHospital):
    pass


class HospitalProfileUpdate(BaseModel):
    password: Optional[str] = Field(default=None, min_length=8, max_length=255)
    location: Optional[str] = Field(default=None, max_length=255)

    model_config = ConfigDict(from_attributes=True)
