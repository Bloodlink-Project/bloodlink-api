from datetime import datetime
from typing import Optional
from uuid import UUID
from pydantic import BaseModel, Field, ConfigDict
from app.model.enums import BloodGroup, BloodUnitStatus, ComponentType
from app.schema.base_schema import FindBase, ModelBaseInfo, SearchOptions


class BloodUnitBase(BaseModel):
    component_type: ComponentType = Field(...)
    quantity: int = Field(..., gt=0)
    status: BloodUnitStatus = Field(...)
    expiry_date: datetime = Field(...)
    hospital_id: Optional[UUID] = Field(
        default=None, foreign_key="hospitals.id", nullable=True
    )
    donation_id: UUID = Field(..., foreign_key="donations.id")

    model_config = ConfigDict(from_attributes=True)


class BloodUnit(ModelBaseInfo, BloodUnitBase):
    pass


class BloodUnitCreate(BloodUnitBase):
    pass


class BloodUnitUpdate(BaseModel):
    component_type: Optional[ComponentType] = Field(default=None)
    quantity: Optional[int] = Field(default=None, gt=0)
    status: Optional[BloodUnitStatus] = Field(default=None)
    expiry_date: Optional[datetime] = Field(default=None)
    hospital_id: Optional[UUID] = Field(
        default=None, foreign_key="hospitals.id", nullable=True
    )
    donation_id: Optional[UUID] = Field(default=None, foreign_key="donations.id")

    model_config = ConfigDict(from_attributes=True)


class FindBloodUnit(FindBase):
    component_type__eq: Optional[ComponentType] = None
    blood_group__eq: Optional[BloodGroup] = None
    quantity__gt: Optional[int] = None
    quantity__lt: Optional[int] = None
    status__eq: Optional[BloodUnitStatus] = None
    expiry_date__gt: Optional[datetime] = None
    expiry_date__lt: Optional[datetime] = None
    donation_id__eq: Optional[UUID] = None
    hospital_id__eq: Optional[UUID] = None


class FindBloodUnitResult(BaseModel):
    items: list[BloodUnit]
    search_options: SearchOptions
