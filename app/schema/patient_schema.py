from datetime import datetime
from typing import TYPE_CHECKING, Optional
import uuid
from pydantic import BaseModel, ConfigDict

from app.schema.base_schema import FindBase
from app.schema.hospital_schema import Hospital
from app.schema.user_schema import Donor

from app.schema.transfusion_schema import TransfusionBase


class PatientBase(BaseModel):
    id: uuid.UUID
    first_name: Optional[str]
    last_name: Optional[str]
    date_of_birth: Optional[datetime]
    gender: Optional[str]
    phone_number: Optional[str] = None
    emr_id: Optional[str]
    hospital_id: Optional[uuid.UUID]
    hospital: Optional["Hospital"] = None
    transfusions: Optional[list["TransfusionBase"]] = None
    user_info: Optional["Donor"] = None

    model_config = ConfigDict(from_attributes=True)


class PatientCreate(BaseModel):
    id: Optional[uuid.UUID] = None
    first_name: str
    last_name: str
    date_of_birth: Optional[datetime]
    gender: str
    phone_number: Optional[str] = None
    emr_id: Optional[str] = None
    hospital_id: uuid.UUID

    model_config = ConfigDict(from_attributes=True)


class PatientBulkCreate(BaseModel):
    patients: list[PatientCreate]

    model_config = ConfigDict(from_attributes=True)


class PatientUpdate(BaseModel):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    date_of_birth: Optional[datetime] = None
    gender: Optional[str] = None
    phone_number: Optional[str] = None
    emr_id: Optional[str] = None
    hospital_id: Optional[uuid.UUID] = None

    model_config = ConfigDict(from_attributes=True)


class Patient(PatientBase):
    pass


class FindPatient(FindBase):
    first_name__like: Optional[str] = None
    last_name__like: Optional[str] = None
    date_of_birth__gt: Optional[datetime] = None
    date_of_birth__lt: Optional[datetime] = None
    gender__like: Optional[str] = None
    phone_number__like: Optional[str] = None


class FindPatientResult(BaseModel):
    items: Optional[list[Patient]]
    search_options: Optional[dict] = None
