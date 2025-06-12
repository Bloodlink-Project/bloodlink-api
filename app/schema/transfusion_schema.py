from datetime import datetime
from typing import Optional
import uuid
from pydantic import BaseModel, ConfigDict

from app.model.enums import BloodGroup
from app.schema.base_schema import ModelBaseInfo, SearchOptions
from app.schema.blood_unit_schema import BloodUnitBase
from app.schema.hospital_schema import HospitalBase


class Patient(BaseModel):
    id: uuid.UUID
    first_name: Optional[str]
    last_name: Optional[str]
    date_of_birth: Optional[datetime]
    gender: Optional[str]
    phone_number: Optional[str] = None
    emr_id: Optional[str]
    hospital_id: Optional[uuid.UUID]


class MedicalStaff(BaseModel):
    id: uuid.UUID
    email: str
    first_name: Optional[str]
    last_name: Optional[str]
    is_active: bool
    is_superuser: bool
    gender: Optional[str] = None
    date_of_birth: Optional[datetime] = None


class TransfusionBase(BaseModel):
    blood_group: BloodGroup
    usage_date: datetime
    notes: Optional[str]

    patient_id: uuid.UUID
    hospital_id: uuid.UUID
    medical_staff_id: uuid.UUID

    model_config = ConfigDict(from_attributes=True)


class TransfusionCreate(TransfusionBase):
    units: Optional[list[uuid.UUID]] = None


class TransfusionUpdate(BaseModel):
    blood_group: Optional[BloodGroup] = None
    patient_id: Optional[uuid.UUID] = None
    usage_date: Optional[datetime] = None
    notes: Optional[str] = None

    hospital_id: Optional[uuid.UUID] = None
    medical_staff_id: Optional[uuid.UUID] = None

    model_config = ConfigDict(from_attributes=True)


class TransfusionRead(ModelBaseInfo, TransfusionBase):
    patient: Patient
    hospital: Optional[HospitalBase] = None
    medical_staff: Optional[MedicalStaff] = None
    units: Optional[list[BloodUnitBase]] = None


class FindTransfusion(BaseModel):
    blood_group__eq: Optional[BloodGroup] = None
    usage_date__gt: Optional[datetime] = None
    usage_date__lt: Optional[datetime] = None
    patient_id__eq: Optional[str] = None
    hospital_id__eq: Optional[uuid.UUID] = None
    medical_staff_id__eq: Optional[uuid.UUID] = None
    notes__like: Optional[str] = None


class FindTransfusionResult(BaseModel):
    items: list[TransfusionRead]
    search_options: SearchOptions

    model_config = ConfigDict(from_attributes=True)
