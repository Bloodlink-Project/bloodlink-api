"""Movement schema module."""

from typing import Optional
import uuid
from pydantic import BaseModel, ConfigDict
from app.model.enums import EntityType, MovementStatus


class MovementCreate(BaseModel):
    from_type: EntityType
    from_collection_center_id: Optional[uuid.UUID] = None
    from_bloodbank_id: Optional[uuid.UUID] = None

    to_type: EntityType
    to_collection_center_id: Optional[uuid.UUID] = None
    to_bloodbank_id: Optional[uuid.UUID] = None
    to_hospital_id: Optional[uuid.UUID] = None

    requested_by_id: uuid.UUID
    tracking_id: Optional[uuid.UUID] = uuid.uuid4()

    notes: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)


class DonationMovementCreate(MovementCreate):
    donation_id: uuid.UUID


class BloodUnitMovementCreate(MovementCreate):
    blood_unit_id: uuid.UUID


class MovementUpdate(BaseModel):
    notes: Optional[str] = None
    status: Optional[MovementStatus] = None


class MovementConfirm(BaseModel):
    confirmed_by_id: uuid.UUID
    notes: Optional[str] = None


class MovementCancel(BaseModel):
    cancelled_by_id: uuid.UUID
    notes: Optional[str] = None
