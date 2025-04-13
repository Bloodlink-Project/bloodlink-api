from datetime import datetime
from typing import Optional, List
from uuid import UUID
from pydantic import BaseModel, ConfigDict
from app.model.enums import BloodGroup, DonationStatus
from app.schema.base_schema import FindBase, ModelBaseInfo, SearchOptions
from app.schema.blood_unit_schema import FindBloodUnit
from app.schema.blood_test_schema import FindBloodTestType
from app.schema.collection_center import CollectionCenterRead
from app.schema.user_schema import FindUser

class DonationBase(BaseModel):
    blood_group: BloodGroup
    quantity: int
    collection_date: datetime
    status: DonationStatus = DonationStatus.STORED
    donor_id: UUID
    collection_center_id: Optional[UUID] = None

    model_config = ConfigDict(from_attributes=True)

class DonationCreate(DonationBase):
    pass

class DonationUpdate(BaseModel):
    blood_group: Optional[BloodGroup] = None
    quantity: Optional[int] = None
    collection_date: Optional[datetime] = None
    status: Optional[DonationStatus] = None
    collection_center_id: Optional[UUID] = None

    model_config = ConfigDict(from_attributes=True)

class DonationRead(ModelBaseInfo, DonationBase):
    donor: Optional[FindUser] = None
    collection_center: Optional[CollectionCenterRead] = None
    units: List[FindBloodUnit] = []
    blood_tests: List[FindBloodTestType] = []

class FindDonation(FindBase):
    blood_group__eq: Optional[BloodGroup] = None
    donor_id: Optional[UUID] = None
    collection_center_id: Optional[UUID] = None
    status__eq: Optional[DonationStatus] = None
    collection_date__gt: Optional[datetime] = None
    collection_date__lt: Optional[datetime] = None
    quantity__gt: Optional[int] = None
    quantity__lt: Optional[int] = None

class FindDonationResult(BaseModel):
    items: List[DonationRead]
    search_options: SearchOptions

    model_config = ConfigDict(from_attributes=True)