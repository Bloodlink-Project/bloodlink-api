from typing import List, Optional
from uuid import UUID
from datetime import datetime
from app.schema.base_schema import FindBase, FindResult, ModelBaseInfo, SearchOptions
from pydantic import BaseModel, ConfigDict

from app.model.region import Region
from app.schema.user_schema import BaseUser
from app.schema.collection_center import CollectionCenterBase as CollectionCenter


class CampaignBase(BaseModel):
    id: Optional[UUID]
    name: str
    solgan: str
    start_date: datetime
    end_date: datetime
    collection_center_id: UUID
    is_active: bool = True

    model_config = ConfigDict(from_attributes=True)


class CampaignCreate(BaseModel):
    name: str
    solgan: str
    start_date: datetime
    end_date: datetime
    collection_center_id: UUID
    is_active: bool = True

    model_config = ConfigDict(from_attributes=True)


class CampaignUpdate(BaseModel):
    name: Optional[str] = None
    solgan: Optional[str] = None
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None
    collection_center_id: Optional[UUID] = None
    is_active: Optional[bool] = None

    model_config = ConfigDict(from_attributes=True)

class CampaignRead(ModelBaseInfo, CampaignBase):
    collection_center: Optional[CollectionCenter] = None
    region: Optional[Region] = None

    model_config = ConfigDict(from_attributes=True)


class CampaignFind(FindBase):
    search: Optional[str] = None
    collection_center_id: Optional[UUID] = None
    region_id: Optional[UUID] = None
    is_active: Optional[bool] = None

    model_config = ConfigDict(from_attributes=True)


class CampaignSearchOptions(SearchOptions):
    search: Optional[str] = None
    collection_center_id: Optional[UUID] = None
    region_id: Optional[UUID] = None
    is_active: Optional[bool] = None

    model_config = ConfigDict(from_attributes=True)



class CampaignFindResult(FindResult):
    items: Optional[List[CampaignRead]] = None
    search_options: Optional[CampaignSearchOptions] = None