import uuid
from datetime import datetime
from typing import Optional, TYPE_CHECKING

from sqlalchemy import Column
from sqlalchemy import Enum as SQLAlchemyEnum
from sqlmodel import Field, Relationship

from app.model.base_model import BaseModel
from app.model.enums import BloodUnitStatus, ComponentType

if TYPE_CHECKING:
    from app.model.hospital import Hospital
    from app.model.blood_request import BloodResponse
    from app.model.donation import Donation
    from app.model.transfusion import Transfusion


class BloodUnit(BaseModel, table=True):
    """
    BloodUnit represents a bag stored in the blood bank or hospital mini blood banks.
    """

    __tablename__ = "blood_units"

    component_type: ComponentType = Field(
        ...,
        sa_column=Column(
            SQLAlchemyEnum(
                ComponentType,
                values_callable=lambda x: [e.value for e in x],
            )
        ),
    )
    quantity: int = Field(default=0)
    status: BloodUnitStatus = Field(
        ...,
        sa_column=Column(
            SQLAlchemyEnum(
                BloodUnitStatus,
                values_callable=lambda x: [e.value for e in x],
            ),
        ),
    )
    expiry_date: datetime = Field(...)

    # hospital_id = null for units that are stored in blood bank
    hospital_id: Optional[uuid.UUID] = Field(
        default=None, foreign_key="hospitals.id", nullable=True
    )
    response_id: Optional[uuid.UUID] = Field(
        default=None, foreign_key="blood_responses.id", nullable=True
    )
    transfusion_id: Optional[uuid.UUID] = Field(
        default=None, foreign_key="transfusions.id", nullable=True
    )
    donation_id: uuid.UUID = Field(..., foreign_key="donations.id")

    hospital: Optional["Hospital"] = Relationship(back_populates="units")
    response: Optional["BloodResponse"] = Relationship(back_populates="units")
    donation: "Donation" = Relationship(back_populates="units")
    transfusion: Optional["Transfusion"] = Relationship(back_populates="units")
