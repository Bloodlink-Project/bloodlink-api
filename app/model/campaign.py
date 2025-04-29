from datetime import datetime
from typing import TYPE_CHECKING
import uuid

from sqlmodel import Field, Relationship
from app.model.base_model import BaseModel


if TYPE_CHECKING:
    from app.model.collection_center import CollectionCenter



class Campaign(BaseModel, table=True):
    __tablename__ = "campaigns"

    name: str = Field(..., max_length=255)
    solgan: str = Field(..., max_length=255)
    start_date: datetime = Field(...)
    end_date: datetime = Field(...)
    collection_center_id: uuid.UUID = Field(
        ..., foreign_key="collection_centers.id", nullable=True
    )
    collection_center: "CollectionCenter" = Relationship(back_populates="campaigns")
