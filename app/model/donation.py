import uuid
from datetime import datetime
from typing import TYPE_CHECKING, ClassVar

from sqlalchemy import Column
from sqlalchemy import Enum as SQLAlchemyEnum
from sqlmodel import Field, Relationship

from app.model.base_model import BaseModel
from app.model.enums import BloodGroup, DonationStatus, EntityType
from app.model.blood_unit import BloodUnit
from app.model.movement import DonationMovement
from app.schema.region_schema import Region

if TYPE_CHECKING:
    from app.model.blood_test import BloodTest
    from app.model.collection_center import CollectionCenter
    from app.model.user import DonorUser


class Donation(BaseModel, table=True):
    """
    Donation represents a blood donation event by a donor.
    """

    __tablename__ = "donations"

    blood_group: BloodGroup = Field(
        ...,
        sa_column=Column(
            SQLAlchemyEnum(
                BloodGroup,
                values_callable=lambda x: [e.value for e in x],
            )
        ),
    )
    quantity: int = Field(default=0)
    collection_date: datetime = Field(...)

    donor_id: uuid.UUID = Field(..., foreign_key="donor_users.id")
    collection_center_id: uuid.UUID = Field(
        ..., foreign_key="collection_centers.id", nullable=True
    )

    current_location_type: EntityType = Field(
        default=None,
        sa_column=Column(
            SQLAlchemyEnum(
                EntityType,
                values_callable=lambda x: [e.value for e in x],
            )
        ),
    )
    current_collection_center_id: uuid.UUID = Field(
        default=None, foreign_key="collection_centers.id", nullable=True
    )
    current_bloodbank_id: uuid.UUID = Field(
        default=None, foreign_key="regions.id", nullable=True
    )

    donor: "DonorUser" = Relationship(back_populates="donations")
    collection_center: "CollectionCenter" = Relationship(
        back_populates="donations",
        sa_relationship_kwargs={
            "foreign_keys": "[Donation.collection_center_id]",
        },
    )
    units: list["BloodUnit"] = Relationship(back_populates="donation")
    blood_tests: list["BloodTest"] = Relationship(back_populates="donation")
    status: DonationStatus = Field(
        default=DonationStatus.STORED.value,
        sa_column=Column(
            SQLAlchemyEnum(
                DonationStatus,
                values_callable=lambda x: [e.value for e in x],
            )
        ),
    )
    current_collection_center: "CollectionCenter" = Relationship(
        back_populates="current_donations",
        sa_relationship_kwargs={
            "foreign_keys": "[Donation.current_collection_center_id]"
        },
    )
    current_bloodbank: "Region" = Relationship(
        back_populates="current_donations",
        sa_relationship_kwargs={"foreign_keys": "[Donation.current_bloodbank_id]"},
    )
    movements: list["DonationMovement"] = Relationship(back_populates="donation")

    eagers: ClassVar[list] = [
        "donor",
        "collection_center",
        "units",
        "blood_tests",
        "current_collection_center",
        "current_bloodbank",
        "movements",
    ]
