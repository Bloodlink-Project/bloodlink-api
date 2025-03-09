import uuid
from typing import TYPE_CHECKING
from datetime import datetime
from sqlalchemy import Column, Enum as SQLAlchemyEnum
from sqlmodel import Field, Relationship
from app.model.base_model import BaseModel
from app.model.enums import BloodGroup

if TYPE_CHECKING:
    from app.model.hospital import Hospital

class Transfusion(BaseModel, table=True):
    __tablename__ = "transfusions"

    hospital_id: uuid.UUID = Field(..., foreign_key="hospitals.id")
    blood_group: BloodGroup = Field(..., sa_column=Column(SQLAlchemyEnum(BloodGroup)))
    units_used: int = Field(...)
    usage_date: datetime = Field(...)

    hospital: "Hospital" = Relationship(back_populates="transfusions")