from datetime import datetime
from pydantic import BaseModel, EmailStr, Field, ConfigDict
from app.model.enums import HospitalStatus
from app.schema.base_schema import FindBase, ModelBaseInfo


class BaseHospital(BaseModel):
    name: str | None = Field(default=None, max_length=255)
    email: EmailStr
    license_document: str | None = Field(default=None, max_length=500)
    location: str | None = Field(default=None, max_length=255)
    status: HospitalStatus = HospitalStatus.pending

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


class HospitalUpdate(BaseModel):
    license_document: str | None = Field(default=None, max_length=500)
    address: str | None = Field(default=None)
    location: str | None = Field(default=None, max_length=255)


class FindHospital(FindBase, BaseHospital):
    pass
