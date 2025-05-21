"""Schema for Region model."""

from typing import Optional
import uuid
from pydantic import BaseModel, ConfigDict

from app.schema.base_schema import FindBase

from app.schema.collection_center import CollectionCenterBase as CollectionCenter
from app.schema.user_schema import BaseUser, BloodbankUser


class RegionBase(BaseModel):
    """Base model for Region schema."""

    id: uuid.UUID
    name: str
    code: str
    phone_number: str
    address: str
    director_id: Optional[uuid.UUID] = None

    model_config = ConfigDict(from_attributes=True)


class RegionCreate(BaseModel):
    """Schema for creating a new Region."""

    name: str
    code: str
    phone_number: str
    address: str
    director_id: uuid.UUID

    model_config = ConfigDict(from_attributes=True)


class RegionUpdate(BaseModel):
    """Schema for updating an existing Region."""

    name: Optional[str] = None
    code: Optional[str] = None
    phone_number: Optional[str] = None
    address: Optional[str] = None
    director_id: Optional[uuid.UUID] = None

    model_config = ConfigDict(from_attributes=True)


class Region(RegionBase):
    """Schema for Region model."""

    director: Optional["BaseUser"] = None
    collection_centers: Optional[list["CollectionCenter"]] = None
    staff: Optional[list["BaseUser"]] = None


class FindRegion(FindBase):
    """Schema for searching Regions."""

    name__like: Optional[str] = None
    code__like: Optional[str] = None
    phone_number__like: Optional[str] = None
    address__like: Optional[str] = None


class FindRegionResult(BaseModel):
    """Schema for the result of a Region search."""

    items: Optional[list[Region]]
    search_options: Optional[dict] = None
