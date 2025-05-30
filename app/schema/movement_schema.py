"""Movement schema module."""

from datetime import datetime
from typing import Optional
import uuid
from pydantic import BaseModel, ConfigDict
from app.model.enums import EntityType, MovementStatus
from app.schema.blood_unit_schema import BloodUnitBase
from app.schema.collection_center import CollectionCenterBase
from app.schema.donation import DonationBase
from app.schema.hospital_schema import HospitalBase
from app.schema.region_schema import RegionBase
from app.schema.user_schema import BaseUser


class MovementCreate(BaseModel):
    from_type: EntityType
    from_collection_center_id: Optional[uuid.UUID] = None
    from_bloodbank_id: Optional[uuid.UUID] = None

    to_type: EntityType
    to_collection_center_id: Optional[uuid.UUID] = None
    to_bloodbank_id: Optional[uuid.UUID] = None
    to_hospital_id: Optional[uuid.UUID] = None

    requested_by_id: uuid.UUID
    carrier_id: Optional[uuid.UUID] = None
    tracking_id: Optional[uuid.UUID] = None

    notes: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)


class MovementUpdate(BaseModel):
    notes: Optional[str] = None
    status: Optional[MovementStatus] = None


class AssignCarrier(BaseModel):
    carrier_id: uuid.UUID


class MovementCancel(BaseModel):
    cancelled_by_id: uuid.UUID
    notes: Optional[str] = None


# Donation movement
class DonationMovementCreate(MovementCreate):
    donation_id: uuid.UUID


class DonationMovement(BaseModel):
    id: uuid.UUID
    from_type: EntityType
    from_collection_center_id: Optional[uuid.UUID] = None
    from_bloodbank_id: Optional[uuid.UUID] = None

    to_type: EntityType
    to_collection_center_id: Optional[uuid.UUID] = None
    to_bloodbank_id: Optional[uuid.UUID] = None

    status: MovementStatus
    completed_at: Optional[datetime] = None

    requested_by_id: uuid.UUID

    sender_confirmed: bool
    sender_confirmed_at: Optional[datetime] = None
    sender_confirmed_by_id: Optional[uuid.UUID] = None

    carrier_confirmed_pickup: bool
    carrier_confirmed_pickup_at: Optional[datetime] = None
    carrier_confirmed_delivery: bool
    carrier_confirmed_delivery_at: Optional[datetime] = None
    carrier_id: Optional[uuid.UUID] = None

    receiver_confirmed: bool
    receiver_confirmed_at: Optional[datetime] = None
    receiver_confirmed_by_id: Optional[uuid.UUID] = None

    # relations
    donation: DonationBase
    from_collection_center: Optional[CollectionCenterBase] = None
    from_bloodbank: Optional[RegionBase] = None

    to_collection_center: Optional[CollectionCenterBase] = None
    to_bloodbank: Optional[RegionBase] = None

    requested_by: BaseUser

    sender_confirmed_by: Optional[BaseUser] = None
    receiver_confirmed_by: Optional[BaseUser] = None
    carrier: Optional[BaseUser] = None

    tracking_id: uuid.UUID

    notes: Optional[str] = None

    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class FindDonationMovement(BaseModel):
    donation_id__eq: Optional[uuid.UUID] = None
    tracking_id__eq: Optional[uuid.UUID] = None
    carrier_id__eq: Optional[uuid.UUID] = None
    status__eq: Optional[MovementStatus] = None
    status__neq: Optional[MovementStatus] = None
    status__in: Optional[str] = None


class FindDonationMovementResult(BaseModel):
    items: Optional[list[DonationMovement]]
    search_options: Optional[dict] = None

    model_config = ConfigDict(from_attributes=True)


# Blood unit movement
class BloodUnitMovementCreate(MovementCreate):
    blood_unit_id: uuid.UUID


class BloodUnitMovement(BaseModel):
    id: uuid.UUID
    from_type: EntityType
    from_bloodbank_id: Optional[uuid.UUID] = None

    to_type: EntityType
    to_hospital_id: Optional[uuid.UUID] = None

    status: MovementStatus
    completed_at: Optional[datetime] = None

    requested_by_id: uuid.UUID

    sender_confirmed: bool
    sender_confirmed_at: Optional[datetime] = None
    sender_confirmed_by_id: Optional[uuid.UUID] = None

    carrier_confirmed_pickup: bool
    carrier_confirmed_pickup_at: Optional[datetime] = None
    carrier_confirmed_delivery: bool
    carrier_confirmed_delivery_at: Optional[datetime] = None
    carrier_id: Optional[uuid.UUID] = None

    receiver_confirmed: bool
    receiver_confirmed_at: Optional[datetime] = None
    receiver_confirmed_by_id: Optional[uuid.UUID] = None
    receiver_hospital_confirmed_by_id: Optional[uuid.UUID] = None

    # relations
    unit: BloodUnitBase
    from_bloodbank: Optional[RegionBase] = None

    to_hospital: Optional[HospitalBase] = None

    requested_by: BaseUser

    sender_confirmed_by: Optional[BaseUser] = None
    receiver_confirmed_by: Optional[BaseUser] = None
    receiver_hospital_confirmed_by: Optional[BaseUser] = None
    carrier: Optional[BaseUser] = None

    tracking_id: uuid.UUID

    notes: Optional[str] = None

    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class FindBloodUnitMovement(BaseModel):
    to_hospital_id__eq: Optional[uuid.UUID] = None
    blood_unit_id__eq: Optional[uuid.UUID] = None
    tracking_id__eq: Optional[uuid.UUID] = None
    carrier_id__eq: Optional[uuid.UUID] = None
    status__eq: Optional[MovementStatus] = None
    status__neq: Optional[MovementStatus] = None
    status__in: Optional[str] = None


class FindBloodUnitMovementResult(BaseModel):
    items: Optional[list[BloodUnitMovement]]
    search_options: Optional[dict] = None

    model_config = ConfigDict(from_attributes=True)
