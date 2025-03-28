from typing import Optional
from app.schema.base_schema import ModelBaseInfo
from pydantic import BaseModel

class DonationCenterBase(BaseModel):
    name: str
    latitude: float
    longitude: float
    is_active: bool = True

class DonationCenterCreate(DonationCenterBase):
    pass

class DonationCenterUpdate(BaseModel):
    name: Optional[str] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    is_active: Optional[bool] = None

class DonationCenterRead(ModelBaseInfo, DonationCenterBase):
    pass

class DonationCenterSearch(BaseModel):
    name: Optional[str] = None
    is_active: Optional[bool] = None
    page: Optional[int] = None
    page_size: Optional[int] = None
    ordering: Optional[str] = None 