from datetime import datetime
from typing import Optional, List
from uuid import UUID
from pydantic import BaseModel, ConfigDict
from sqlmodel import Field
from app.model.blood_test import BloodTest
from app.model.blood_unit import BloodUnit
from app.model.enums import BloodGroup, DonationStatus, EntityType
from app.model.movement import DonationMovement
from app.schema.base_schema import FindBase, ModelBaseInfo, SearchOptions
from app.schema.collection_center import CollectionCenterBase as CollectionCenter
from app.schema.region_schema import RegionBase
from app.schema.user_schema import DonorPlain


class DonationBase(BaseModel):
    id: UUID
    blood_group: BloodGroup
    quantity: int
    collection_date: datetime
    status: DonationStatus = DonationStatus.STORED
    donor_id: UUID
    collection_center_id: Optional[UUID] = None
    current_location_type: Optional[EntityType] = None
    current_collection_center_id: Optional[UUID] = None
    current_bloodbank_id: Optional[UUID] = None

    model_config = ConfigDict(from_attributes=True)


class DonationCreate(BaseModel):
    blood_group: BloodGroup
    quantity: int
    collection_date: datetime
    status: DonationStatus = DonationStatus.STORED
    donor_id: UUID
    collection_center_id: Optional[UUID] = None

    model_config = ConfigDict(from_attributes=True)


class DonationUpdate(BaseModel):
    blood_group: Optional[BloodGroup] = None
    quantity: Optional[int] = None
    collection_date: Optional[datetime] = None
    status: Optional[DonationStatus] = None
    collection_center_id: Optional[UUID] = None

    model_config = ConfigDict(from_attributes=True)


class DonationRead(ModelBaseInfo, DonationBase):
    donor: Optional[DonorPlain] = None
    collection_center: Optional[CollectionCenter] = None
    units: List[BloodUnit] = Field(default_factory=list)
    blood_tests: List[BloodTest] = Field(default_factory=list)
    movements: List[DonationMovement] = Field(default_factory=list)
    current_bloodbank: Optional[RegionBase] = None
    current_collection_center: Optional[CollectionCenter] = None


class FindDonation(FindBase):
    blood_group__eq: Optional[BloodGroup] = None
    donor_id: Optional[UUID] = None
    collection_center_id: Optional[UUID] = None
    status__eq: Optional[DonationStatus] = None
    collection_date__gt: Optional[datetime] = None
    collection_date__lt: Optional[datetime] = None
    quantity__gt: Optional[int] = None
    quantity__lt: Optional[int] = None
    id__in: Optional[str] = None


class FindDonationResult(BaseModel):
    items: List[DonationRead]
    search_options: SearchOptions

    model_config = ConfigDict(from_attributes=True)
