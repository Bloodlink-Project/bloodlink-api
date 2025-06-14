from datetime import datetime
from typing import List, Optional
from uuid import UUID
from pydantic import BaseModel, EmailStr, Field, ConfigDict
from app.model.enums import HospitalAccountStatus
from app.schema.base_schema import FindBase, ModelBaseInfo, SearchOptions


class HospitalBase(BaseModel):
    id: UUID
    name: str | None = Field(default=None, max_length=255)
    license_document: str | None = Field(default=None, max_length=500)
    location: str | None = Field(default=None, max_length=255)
    status: HospitalAccountStatus = HospitalAccountStatus.PENDING
    fhir_url: str | None = Field(default=None, max_length=255)

    model_config = ConfigDict(from_attributes=True)


class Hospital(ModelBaseInfo, HospitalBase):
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
    name__eq: Optional[str] = None
    name__like: Optional[str] = None
    location__like: Optional[str] = None
    status__eq: Optional[HospitalAccountStatus] = None


class FindHospitalStaff(FindBase):
    hospital_id__eq: Optional[UUID] = None
    first_name__like: Optional[str] = None
    last_name__like: Optional[str] = None
    email__like: Optional[str] = None
    status__like: Optional[str] = None


class FindHospitalResult(BaseModel):
    items: Optional[List[Hospital]]
    search_options: Optional[SearchOptions]


class HospitalUpdate(BaseModel):
    name: str | None = Field(default=None, max_length=255)
    license_document: str | None = Field(default=None, max_length=500)
    location: Optional[str] = Field(default=None, max_length=255)
    status: Optional[HospitalAccountStatus] = HospitalAccountStatus.PENDING
    fhir_url: Optional[str] = Field(default=None, max_length=255)
    client_id: Optional[str] = Field(default=None, max_length=255)
    model_config = ConfigDict(from_attributes=True)
