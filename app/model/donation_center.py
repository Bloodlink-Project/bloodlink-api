from typing import Optional
from sqlalchemy import Column, String, UniqueConstraint
from sqlmodel import Field
from app.model.base_model import BaseModel

class DonationCenter(BaseModel, table=True):
    __tablename__ = "donation_centers"

    name: str = Field(..., max_length=255)
    latitude: float = Field(...)
    longitude: float = Field(...)
    is_active: bool = Field(default=True)

    # Add unique constraint for location
    __table_args__ = (
        UniqueConstraint('latitude', 'longitude', name='unique_location'),
    ) 