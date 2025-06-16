from datetime import datetime
from typing import List, Optional
from uuid import UUID
from pydantic import BaseModel, Field, ConfigDict
from app.model.enums import BloodGroup, BloodUnitStatus, ComponentType, EntityType
from app.model.movement import BloodUnitMovement
from app.model.transfusion import Transfusion
from app.schema.base_schema import FindBase, ModelBaseInfo, SearchOptions
from app.schema.blood_request_schema import BloodResponseBase
from app.schema.donation import DonationBase
from app.schema.hospital_schema import HospitalBase
from app.schema.region_schema import RegionBase


class BloodUnitBase(BaseModel):
    id: UUID
    component_type: ComponentType = Field(...)
    quantity: int = Field(..., gt=0)
    status: BloodUnitStatus = Field(...)
    expiry_date: datetime = Field(...)
    hospital_id: Optional[UUID] = Field(
        default=None, foreign_key="hospitals.id", nullable=True
    )
    donation_id: UUID = Field(..., foreign_key="donations.id")
    current_location_type: EntityType
    current_bloodbank_id: Optional[UUID]
    current_hospital_id: Optional[UUID]
    transfusion_id: Optional[UUID]

    model_config = ConfigDict(from_attributes=True)


class BloodUnit(ModelBaseInfo, BloodUnitBase):
    donation: DonationBase
    current_bloodbank: Optional[RegionBase]
    current_hospital: Optional[HospitalBase]
    transfusion: Optional[Transfusion]
    movements: List[BloodUnitMovement] = Field(default_factory=list)
    response: Optional[BloodResponseBase] = None


class BloodUnitCreate(BaseModel):
    component_type: ComponentType = Field(...)
    quantity: int = Field(..., gt=0)
    status: Optional[BloodUnitStatus] = BloodUnitStatus.AVAILABLE
    expiry_date: datetime
    current_location_type: Optional[EntityType] = Field(
        default=None,
        description="Type of the current location (e.g., 'bloodbank', 'hospital')",
    )

    current_bloodbank_id: Optional[UUID] = Field(default=None, foreign_key="regions.id")
    current_hospital_id: Optional[UUID] = Field(
        default=None, foreign_key="hospitals.id"
    )
    donation_id: UUID = Field(..., foreign_key="donations.id")

    model_config = ConfigDict(from_attributes=True)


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
    id__in: Optional[str] = None
    component_type__eq: Optional[ComponentType] = None
    blood_group__eq: Optional[BloodGroup] = None
    quantity__gt: Optional[int] = None
    quantity__lt: Optional[int] = None
    status__eq: Optional[BloodUnitStatus] = None
    expiry_date__gt: Optional[datetime] = None
    expiry_date__lt: Optional[datetime] = None
    donation_id__eq: Optional[UUID] = None
    hospital_id__eq: Optional[UUID] = None
    blood_group__like: Optional[str] = None
    component_type__like: Optional[str] = None
    current_location_type__eq: Optional[EntityType] = None
    current_location_type__like: Optional[str] = None
    current_hospital_id__eq: Optional[UUID] = None
    current_bloodbank_id__eq: Optional[UUID] = None


class FindBloodUnitResult(BaseModel):
    items: list[BloodUnit]
    search_options: SearchOptions
