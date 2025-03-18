from datetime import datetime
from typing import List, Optional
from uuid import UUID
from pydantic import BaseModel, Field, ConfigDict
from app.model.enums import BloodGroup, BloodRequestStatus
from app.schema.base_schema import FindBase, ModelBaseInfo, SearchOptions


class BloodRequestItemBase(BaseModel):
    blood_group: BloodGroup
    quantity: int = Field(..., gt=0)

    model_config = ConfigDict(from_attributes=True)


class BloodRequestItemCreate(BloodRequestItemBase):
    pass


class BloodRequestItem(ModelBaseInfo, BloodRequestItemBase):
    group_id: UUID


class BloodRequestCreate(BaseModel):
    notes: str | None = None
    items: List[BloodRequestItemCreate]

    model_config = ConfigDict(from_attributes=True)


class BloodRequestGroupBase(BaseModel):
    hospital_id: UUID
    notes: str | None = None
    status: BloodRequestStatus = BloodRequestStatus.PENDING
    request_date: datetime = Field(default_factory=datetime.utcnow)
    items: List[BloodRequestItemCreate]

    model_config = ConfigDict(from_attributes=True)


class BloodRequestGroup(ModelBaseInfo, BloodRequestGroupBase):
    items: List[BloodRequestItem]


class FindBloodRequest(FindBase):
    hospital_id: UUID | None = None
    status: BloodRequestStatus | None = None
    from_date: datetime | None = None
    to_date: datetime | None = None
    ordering: str = "-created_at"


class FindBloodRequestResult(BaseModel):
    founds: List[BloodRequestGroup]
    search_options: SearchOptions
