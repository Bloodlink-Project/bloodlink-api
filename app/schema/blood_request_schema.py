from datetime import datetime
from typing import List, Optional
from uuid import UUID
from pydantic import BaseModel, Field, ConfigDict
from app.model.enums import (
    BloodGroup,
    BloodRequestPriority,
    BloodRequestStatus,
    ComponentType,
)
from app.schema.base_schema import FindBase, ModelBaseInfo, SearchOptions
from app.schema.hospital_schema import HospitalBase


class BloodRequestItemBase(BaseModel):
    blood_group: BloodGroup
    component_type: ComponentType
    quantity: int = Field(..., gt=0)
    priority: BloodRequestPriority

    model_config = ConfigDict(from_attributes=True)


class BloodRequestItem(ModelBaseInfo, BloodRequestItemBase):
    id: UUID
    request_id: UUID


class BloodRequestItemCreate(ModelBaseInfo, BloodRequestItemBase):
    request_id: UUID


class BloodRequestBase(BaseModel):
    hospital_id: UUID
    notes: str | None = None
    status: BloodRequestStatus = BloodRequestStatus.PENDING
    due_date: datetime = Field(default_factory=datetime.utcnow)
    items: List[BloodRequestItemBase]

    model_config = ConfigDict(from_attributes=True)


class BloodRequestCreate(BloodRequestBase):
    pass


class BloodRequestUpdate(BaseModel):
    notes: str | None = None
    status: BloodRequestStatus = BloodRequestStatus.PENDING
    due_date: datetime = Field(default_factory=datetime.utcnow)
    items: List[BloodRequestItemBase]

    model_config = ConfigDict(from_attributes=True)


class BloodRequestItemUpdate(BloodRequestItemBase):
    pass


class BloodResponseBase(BaseModel):
    request_id: UUID
    tracking_id: UUID

    model_config = ConfigDict(from_attributes=True)


class BloodRequest(ModelBaseInfo, BloodRequestBase):
    id: UUID
    items: List[BloodRequestItem]
    hospital: HospitalBase
    response: List[BloodResponseBase] = Field(default_factory=list)


class ApproveBloodRequest(BaseModel):
    request_id: UUID
    tracking_id: UUID
    units: List[UUID]

    model_config = ConfigDict(from_attributes=True)


class FindBloodRequest(FindBase):
    hospital_id__eq: UUID | None = None
    status__eq: BloodRequestStatus | None = None
    status__like: str | None = None
    created_at__gt: datetime | None = None
    created_at__lt: datetime | None = None
    ordering: str = "-created_at"


class FindBloodRequestResult(BaseModel):
    items: List[BloodRequest]
    search_options: SearchOptions
