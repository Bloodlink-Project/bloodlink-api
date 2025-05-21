from typing import Optional
from uuid import UUID
from app.schema.base_schema import FindBase, ModelBaseInfo, SearchOptions
from pydantic import BaseModel, ConfigDict

from app.model.region import Region
from app.schema.user_schema import BaseUser


class CollectionCenterBase(BaseModel):
    id: Optional[UUID]
    name: str
    location: str
    contact: str
    latitude: float
    longitude: float
    manager_id: UUID
    region_id: UUID
    is_active: bool = True
    opens_at: str | None = None
    closes_at: str | None = None

    model_config = ConfigDict(from_attributes=True)


class CollectionCenterCreate(BaseModel):
    name: str
    location: str
    contact: str
    latitude: float
    longitude: float
    manager_id: UUID
    region_id: UUID
    is_active: bool = True
    opens_at: str | None = None
    closes_at: str | None = None

    model_config = ConfigDict(from_attributes=True)


class CollectionCenterUpdate(BaseModel):
    name: Optional[str] = None
    location: Optional[str] = None
    manager_id: Optional[UUID] = None
    region_id: Optional[UUID] = None
    contact: Optional[str] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    is_active: Optional[bool] = None
    opens_at: Optional[str] = None
    closes_at: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)


class CollectionCenterRead(ModelBaseInfo, CollectionCenterBase):
    manager: Optional["BaseUser"] = None
    region: Optional["Region"] = None


class FindCollectionCenter(FindBase):
    name__eq: Optional[str] = None
    name__like: Optional[str] = None
    location__like: Optional[str] = None
    manager_id__eq: Optional[UUID] = None
    region_id__eq: Optional[UUID] = None
    contact__like: Optional[str] = None
    latitude__gt: Optional[float] = None
    latitude__lt: Optional[float] = None
    longitude__gt: Optional[float] = None
    longitude__lt: Optional[float] = None
    is_active__eq: Optional[bool] = None


class FindCollectionCenterResult(BaseModel):
    items: list[CollectionCenterRead]
    search_options: SearchOptions

    model_config = ConfigDict(from_attributes=True)
