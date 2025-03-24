from datetime import datetime
from typing import List, Optional
from uuid import UUID
from pydantic import BaseModel, EmailStr, Field, ConfigDict
from app.model.enums import HospitalAccountStatus
from app.schema.base_schema import FindBase, ModelBaseInfo, SearchOptions


class BaseHospital(BaseModel):
    name: str | None = Field(default=None, max_length=255)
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


class FindHospital(FindBase):
    pass


class FindHospitalStaff(FindBase):
    hospital_id__eq: Optional[UUID] = None


class FindHospitalResult(BaseModel):
    items: Optional[List[Hospital]]
    search_options: Optional[SearchOptions]


class HospitalUpdate(BaseModel):
    name: str | None = Field(default=None, max_length=255)
    license_document: str | None = Field(default=None, max_length=500)
    location: Optional[str] = Field(default=None, max_length=255)
    status: Optional[HospitalAccountStatus] = HospitalAccountStatus.PENDING

    model_config = ConfigDict(from_attributes=True)
