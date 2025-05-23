from datetime import datetime
from typing import Optional
from uuid import UUID
from pydantic import BaseModel, ConfigDict, Field

from app.schema.collection_center import CollectionCenterRead
from app.schema.user_schema import DonorPlain

from datetime import datetime
from typing import Optional
from uuid import UUID
from pydantic import BaseModel, Field

from app.schema.collection_center import CollectionCenterBase as CollectionCenter


class AppointmentBase(BaseModel):
    donor_id: UUID
    collection_center_id: UUID
    scheduled_time: datetime
    notes: Optional[str] = Field(default=None, max_length=500)

class AppointmentCreate(AppointmentBase):
    pass

class AppointmentRead(AppointmentBase):
    id: UUID
    donor: Optional[DonorPlain] = None
    collection_center: Optional[CollectionCenter] = None

    class Config:
        orm_mode = True
        from_attributes = True

class AppointmentList(BaseModel):
    items: list[AppointmentRead]
    search_options: dict

class AppointmentUpdate(BaseModel):
    donor_id: Optional[UUID] = None
    collection_center_id: Optional[UUID] = None
    scheduled_time: Optional[datetime] = None
    notes: Optional[str] = Field(default=None, max_length=500)

    model_config = ConfigDict(from_attributes=True)

class AppointmentFilter(BaseModel):
    donor_id: Optional[UUID] = None
    collection_center_id: Optional[UUID] = None
    scheduled_time_from: Optional[datetime] = None
    scheduled_time_to: Optional[datetime] = None