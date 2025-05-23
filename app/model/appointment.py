from datetime import datetime
import uuid
from typing import TYPE_CHECKING, ClassVar
from sqlmodel import Field, Relationship
from app.model.base_model import BaseModel

if TYPE_CHECKING:
    from app.model.user import DonorUser
    from app.model.collection_center import CollectionCenter


class Appointment(BaseModel, table=True):
    __tablename__ = "appointments"
    donor_id: uuid.UUID = Field(..., foreign_key="donor_users.id")
    collection_center_id: uuid.UUID = Field(..., foreign_key="collection_centers.id")
    scheduled_time: datetime = Field(...)
    notes: str | None = Field(default=None, max_length=500)
    donor: "DonorUser" = Relationship(back_populates=None)
    collection_center: "CollectionCenter" = Relationship(back_populates=None)

    eagers: ClassVar[list] = ["collection_center", "donor"]
