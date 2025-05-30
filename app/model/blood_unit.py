import uuid
from datetime import datetime
from typing import Optional, TYPE_CHECKING, ClassVar

from sqlalchemy import Column
from sqlalchemy import Enum as SQLAlchemyEnum
from sqlmodel import Field, Relationship

from app.model.base_model import BaseModel
from app.model.enums import BloodUnitStatus, ComponentType, EntityType
from app.model.movement import BloodUnitMovement
from app.schema.region_schema import Region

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

    current_location_type: EntityType = Field(
        default=None,
        sa_column=Column(
            SQLAlchemyEnum(
                EntityType,
                values_callable=lambda x: [e.value for e in x],
            )
        ),
    )
    current_bloodbank_id: Optional[uuid.UUID] = Field(
        default=None, foreign_key="regions.id", nullable=True
    )
    current_hospital_id: Optional[uuid.UUID] = Field(
        default=None, foreign_key="hospitals.id", nullable=True
    )

    response_id: Optional[uuid.UUID] = Field(
        default=None, foreign_key="blood_responses.id", nullable=True
    )
    transfusion_id: Optional[uuid.UUID] = Field(
        default=None, foreign_key="transfusions.id", nullable=True
    )
    donation_id: uuid.UUID = Field(..., foreign_key="donations.id")

    current_hospital: Optional["Hospital"] = Relationship(back_populates="units")
    current_bloodbank: Optional["Region"] = Relationship(back_populates="units")
    response: Optional["BloodResponse"] = Relationship(back_populates="units")
    donation: "Donation" = Relationship(back_populates="units")
    transfusion: Optional["Transfusion"] = Relationship(back_populates="units")
    movements: list["BloodUnitMovement"] = Relationship(back_populates="unit")

    eagers: ClassVar[list] = [
        "current_hospital",
        "current_bloodbank",
        "response",
        "donation",
        "transfusion",
        "movements",
    ]
