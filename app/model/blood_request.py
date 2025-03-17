from typing import TYPE_CHECKING
import uuid
from datetime import datetime
from sqlalchemy import Column, Enum as SQLAlchemyEnum
from sqlmodel import Field, Relationship
from app.model.base_model import BaseModel
from app.model.enums import BloodGroup, BloodRequestStatus

if TYPE_CHECKING:
    from app.model.hospital import Hospital


class BloodRequestGroup(BaseModel, table=True):
    __tablename__ = "blood_request_groups"

    hospital_id: uuid.UUID = Field(..., foreign_key="hospitals.id")
    request_date: datetime =  Field(default_factory=datetime.utcnow)
    status: str = Field(  # Use `str` instead of `BloodRequestStatus`
        sa_column=Column(
            SQLAlchemyEnum(
                BloodRequestStatus, 
                values_callable=lambda x: [e.value for e in x]  # Use enum values (e.g., 'pending')
            )
        ),
        default=BloodRequestStatus.PENDING.value  # Explicitly set the default value
    )
    notes: str | None = Field(default=None, max_length=500)

    hospital: "Hospital" = Relationship(back_populates="blood_request_groups")
    items: list["BloodRequestItem"] = Relationship(
        back_populates="group", sa_relationship_kwargs={"cascade": "all, delete-orphan"}
    )


class BloodRequestItem(BaseModel, table=True):
    __tablename__ = "blood_request_items"

    group_id: uuid.UUID = Field(..., foreign_key="blood_request_groups.id")
    blood_group: str = Field( 
        sa_column=Column(
            SQLAlchemyEnum(
                BloodGroup, 
                values_callable=lambda x: [e.value for e in x]  # Use enum values (e.g., 'A+')
            )
        )
    )
    quantity: int = Field(..., gt=0)

    group: BloodRequestGroup = Relationship(back_populates="items")
