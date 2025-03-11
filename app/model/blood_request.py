from typing import TYPE_CHECKING
import uuid
from datetime import datetime
from sqlalchemy import Column, Enum as SQLAlchemyEnum
from sqlmodel import Field, Relationship
from app.model.base_model import BaseModel
from app.model.enums import BloodGroup

if TYPE_CHECKING:
    from app.model.hospital import Hospital

class BloodRequestGroup(BaseModel, table=True):
    __tablename__ = "blood_request_groups"

    hospital_id: uuid.UUID = Field(..., foreign_key="hospitals.id")
    request_date: datetime = Field(default_factory=lambda: datetime.now(datetime.utc))

    status: str = Field(default="pending", max_length=50)

    hospital: "Hospital" = Relationship(back_populates="blood_request_groups")
    items: list["BloodRequestItem"] = Relationship(
        back_populates="group", sa_relationship_kwargs={"cascade": "all, delete-orphan"}
    )


class BloodRequestItem(BaseModel, table=True):
    __tablename__ = "blood_request_items"

    group_id: uuid.UUID = Field(..., foreign_key="blood_request_groups.id")
    blood_group: BloodGroup = Field(..., sa_column=Column(SQLAlchemyEnum(BloodGroup)))
    quantity: int = Field(...)

    group: BloodRequestGroup = Relationship(back_populates="items")