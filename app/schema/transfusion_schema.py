from datetime import datetime
from typing import Optional
import uuid
from pydantic import BaseModel, ConfigDict

from app.model.enums import BloodGroup
from app.schema.base_schema import ModelBaseInfo, SearchOptions
from app.schema.blood_unit_schema import BloodUnit
from app.schema.hospital_schema import Hospital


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
    patient_first_name: str
    patient_last_name: str
    patient_date_of_birth: datetime
    usage_date: datetime
    notes: Optional[str]

    hospital_id: uuid.UUID
    medical_staff_id: uuid.UUID

    model_config = ConfigDict(from_attributes=True)


class TransfusionCreate(TransfusionBase):
    pass


class TransfusionUpdate(BaseModel):
    blood_group: Optional[BloodGroup] = None
    patient_first_name: Optional[str] = None
    patient_last_name: Optional[str] = None
    patient_date_of_birth: Optional[datetime] = None
    usage_date: Optional[datetime] = None
    notes: Optional[str] = None

    hospital_id: Optional[uuid.UUID] = None
    medical_staff_id: Optional[uuid.UUID] = None

    model_config = ConfigDict(from_attributes=True)


class TransfusionRead(ModelBaseInfo, TransfusionBase):
    hospital: Optional[Hospital] = None
    medical_staff: Optional[MedicalStaff] = None
    units: Optional[list[BloodUnit]] = None


class FindTransfusion(BaseModel):
    blood_group__eq: Optional[BloodGroup] = None
    usage_date__gt: Optional[datetime] = None
    usage_date__lt: Optional[datetime] = None
    patient_first_name__like: Optional[str] = None
    patient_last_name__like: Optional[str] = None
    patient_date_of_birth__gt: Optional[datetime] = None
    patient_date_of_birth__lt: Optional[datetime] = None
    hospital_id: Optional[uuid.UUID] = None
    medical_staff_id: Optional[uuid.UUID] = None
    notes__like: Optional[str] = None


class FindTransfusionResult(BaseModel):
    items: list[TransfusionRead]
    search_options: SearchOptions

    model_config = ConfigDict(from_attributes=True)
