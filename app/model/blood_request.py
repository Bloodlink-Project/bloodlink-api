import uuid
from datetime import datetime
from typing import TYPE_CHECKING, ClassVar

from sqlalchemy import Column
from sqlalchemy import Enum as SQLAlchemyEnum
from sqlmodel import Field, Relationship

from app.model.base_model import BaseModel
from app.model.enums import (
    BloodGroup,
    BloodRequestPriority,
    BloodRequestStatus,
    ComponentType,
)

if TYPE_CHECKING:
    from app.model.blood_unit import BloodUnit
    from app.model.hospital import Hospital


class BloodRequest(BaseModel, table=True):
    """
    BloodRequest represents a request for blood components from a hospital.
    """

    __tablename__ = "blood_requests"

    hospital_id: uuid.UUID = Field(..., foreign_key="hospitals.id")
    status: BloodRequestStatus = Field(
        default=BloodRequestStatus.PENDING.value,
        sa_column=Column(
            SQLAlchemyEnum(
                BloodRequestStatus,
                values_callable=lambda x: [e.value for e in x],
            )
        ),
    )
    notes: str | None = Field(default=None, max_length=500)
    rejected_reason: str | None = Field(default=None, max_length=500)
    due_date: datetime = Field(...)

    hospital: "Hospital" = Relationship(back_populates="blood_requests")
    items: list["BloodRequestItem"] = Relationship(
        back_populates="request",
        sa_relationship_kwargs={"cascade": "all, delete-orphan"},
    )
    response: list["BloodResponse"] = Relationship(
        back_populates="request",
        sa_relationship_kwargs={"cascade": "all, delete-orphan"},
    )

    eagers: ClassVar[list] = ["items", "hospital", "response"]


class BloodRequestItem(BaseModel, table=True):
    """
    BloodRequestItem represents a blood component item in a blood request.
    """

    __tablename__ = "blood_request_items"

    request_id: uuid.UUID = Field(..., foreign_key="blood_requests.id")
    blood_group: BloodGroup = Field(
        ...,
        sa_column=Column(
            SQLAlchemyEnum(
                BloodGroup,
                values_callable=lambda x: [e.value for e in x],
            )
        ),
    )
    component_type: ComponentType = Field(
        ...,
        sa_column=Column(
            SQLAlchemyEnum(
                ComponentType,
                values_callable=lambda x: [e.value for e in x],
            )
        ),
    )
    quantity: int = Field(..., gt=0)
    priority: BloodRequestPriority = Field(
        ...,
        sa_column=Column(
            SQLAlchemyEnum(
                BloodRequestPriority,
                values_callable=lambda x: [e.value for e in x],
            )
        ),
    )

    request: BloodRequest = Relationship(back_populates="items")


class BloodResponse(BaseModel, table=True):
    """
    BloodResponse represents a response to a blood request.
    """

    __tablename__ = "blood_responses"

    request_id: uuid.UUID = Field(..., foreign_key="blood_requests.id")

    tracking_id: uuid.UUID = Field(...)

    request: BloodRequest = Relationship(back_populates="response")
    units: list["BloodUnit"] = Relationship(back_populates="response")

    eagers: ClassVar[list] = ["units"]
