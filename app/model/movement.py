"""Movement schema module."""

from datetime import datetime
from typing import ClassVar, Optional, TYPE_CHECKING
import uuid
from sqlmodel import Field, Relationship
from sqlalchemy import Enum as SQLAlchemyEnum, text

from app.model.base_model import BaseModel
from app.model.enums import EntityType, MovementStatus

if TYPE_CHECKING:
    from app.model.blood_unit import BloodUnit
    from app.model.donation import Donation
    from app.model.region import Region
    from app.model.collection_center import CollectionCenter
    from app.model.hospital import Hospital
    from app.model.user import BloodbankUser, HospitalUser


class EntityMovementBase(BaseModel):
    """
    Base class for all entity movements in the system.
    """

    # Movement details
    from_type: EntityType = Field(
        ...,
        sa_type=SQLAlchemyEnum(
            EntityType,
            values_callable=lambda x: [e.value for e in x],
        ),
    )
    from_collection_center_id: uuid.UUID = Field(
        default=None,
        nullable=True,
        foreign_key="collection_centers.id",
    )
    from_bloodbank_id: uuid.UUID = Field(
        default=None,
        nullable=True,
        foreign_key="regions.id",
    )

    to_type: EntityType = Field(
        ...,
        sa_type=SQLAlchemyEnum(
            EntityType,
            values_callable=lambda x: [e.value for e in x],
        ),
    )
    to_collection_center_id: uuid.UUID = Field(
        default=None,
        nullable=True,
        foreign_key="collection_centers.id",
    )
    to_bloodbank_id: uuid.UUID = Field(
        default=None,
        nullable=True,
        foreign_key="regions.id",
    )
    to_hospital_id: uuid.UUID = Field(
        default=None,
        nullable=True,
        foreign_key="hospitals.id",
    )

    # Status tracking
    status: MovementStatus = Field(
        default=MovementStatus.INITIATED,
        sa_type=SQLAlchemyEnum(
            MovementStatus,
            values_callable=lambda x: [e.value for e in x],
        ),
    )

    # Timestamps
    completed_at: Optional[datetime] = Field(default=None)

    # Staff references
    requested_by_id: uuid.UUID = Field(..., foreign_key="bloodbank_users.id")

    # Sender confirmation
    sender_confirmed: bool = Field(default=False)
    sender_confirmed_at: Optional[datetime] = Field(default=None)
    sender_confirmed_by_id: Optional[uuid.UUID] = Field(
        default=None, nullable=True, foreign_key="bloodbank_users.id"
    )

    # Carrier confirmation
    carrier_confirmed_pickup: bool = Field(default=False)
    carrier_confirmed_pickup_at: Optional[datetime] = Field(default=None)
    carrier_confirmed_delivery: bool = Field(default=False)
    carrier_confirmed_delivery_at: Optional[datetime] = Field(default=None)
    carrier_id: Optional[uuid.UUID] = Field(
        default=None, nullable=True, foreign_key="bloodbank_users.id"
    )

    # Receiver confirmation
    receiver_confirmed: bool = Field(default=False)
    receiver_confirmed_at: Optional[datetime] = Field(default=None)
    receiver_confirmed_by_id: Optional[uuid.UUID] = Field(
        default=None, nullable=True, foreign_key="bloodbank_users.id"
    )

    # Tracking info
    tracking_id: uuid.UUID = Field(
        default_factory=uuid.uuid4,
        primary_key=True,
        sa_column_kwargs={"server_default": text("gen_random_uuid()")},
    )
    notes: Optional[str] = Field(default=None)


class DonationMovement(EntityMovementBase, table=True):
    """
    DonationMovement represents the movement of a donation from one location to another.

    It tracks the status of the movement, the staff involved, and the timestamps for
    various actions.
    """

    __tablename__ = "donation_movements"

    donation_id: uuid.UUID = Field(..., foreign_key="donations.id")

    # Relationships
    donation: "Donation" = Relationship(back_populates="movements")
    from_collection_center: Optional["CollectionCenter"] = Relationship(
        sa_relationship_kwargs={
            "foreign_keys": "[DonationMovement.from_collection_center_id]"
        }
    )
    from_bloodbank: Optional["Region"] = Relationship(
        sa_relationship_kwargs={"foreign_keys": "[DonationMovement.from_bloodbank_id]"}
    )
    to_collection_center: Optional["CollectionCenter"] = Relationship(
        sa_relationship_kwargs={
            "foreign_keys": "[DonationMovement.to_collection_center_id]"
        }
    )
    to_bloodbank: Optional["Region"] = Relationship(
        sa_relationship_kwargs={"foreign_keys": "[DonationMovement.to_bloodbank_id]"}
    )
    requested_by: "BloodbankUser" = Relationship(
        sa_relationship_kwargs={"foreign_keys": "[DonationMovement.requested_by_id]"}
    )
    sender_confirmed_by: Optional["BloodbankUser"] = Relationship(
        sa_relationship_kwargs={
            "foreign_keys": "[DonationMovement.sender_confirmed_by_id]"
        }
    )
    receiver_confirmed_by: Optional["BloodbankUser"] = Relationship(
        sa_relationship_kwargs={
            "foreign_keys": "[DonationMovement.receiver_confirmed_by_id]"
        }
    )
    carrier: Optional["BloodbankUser"] = Relationship(
        sa_relationship_kwargs={"foreign_keys": "[DonationMovement.carrier_id]"}
    )

    eagers: ClassVar[list] = [
        "donation",
        "from_collection_center",
        "from_bloodbank",
        "to_collection_center",
        "to_bloodbank",
        "requested_by",
        "sender_confirmed_by",
        "receiver_confirmed_by",
        "carrier",
    ]


class BloodUnitMovement(EntityMovementBase, table=True):
    """
    BloodUnitMovement represents the movement of a blood unit from one location to another.

    It tracks the status of the movement, the staff involved, and the timestamps for
    various actions.
    """

    __tablename__ = "blood_unit_movements"

    blood_unit_id: uuid.UUID = Field(..., foreign_key="blood_units.id")
    receiver_hospital_confirmed_by_id: Optional[uuid.UUID] = Field(
        default=None, foreign_key="hospital_users.id", nullable=True
    )

    # Relationships
    unit: "BloodUnit" = Relationship(back_populates="movements")
    requested_by: "BloodbankUser" = Relationship(
        sa_relationship_kwargs={"foreign_keys": "[BloodUnitMovement.requested_by_id]"}
    )

    from_collection_center: Optional["CollectionCenter"] = Relationship(
        sa_relationship_kwargs={
            "foreign_keys": "[BloodUnitMovement.from_collection_center_id]"
        }
    )
    from_bloodbank: Optional["Region"] = Relationship(
        sa_relationship_kwargs={"foreign_keys": "[BloodUnitMovement.from_bloodbank_id]"}
    )

    to_collection_center: Optional["CollectionCenter"] = Relationship(
        sa_relationship_kwargs={
            "foreign_keys": "[BloodUnitMovement.to_collection_center_id]"
        }
    )
    to_bloodbank: Optional["Region"] = Relationship(
        sa_relationship_kwargs={"foreign_keys": "[BloodUnitMovement.to_bloodbank_id]"}
    )
    to_hospital: Optional["Hospital"] = Relationship(
        sa_relationship_kwargs={"foreign_keys": "[BloodUnitMovement.to_hospital_id]"}
    )

    sender_confirmed_by: Optional["BloodbankUser"] = Relationship(
        sa_relationship_kwargs={
            "foreign_keys": "[BloodUnitMovement.sender_confirmed_by_id]"
        }
    )
    receiver_confirmed_by: Optional["BloodbankUser"] = Relationship(
        sa_relationship_kwargs={
            "foreign_keys": "[BloodUnitMovement.receiver_confirmed_by_id]"
        }
    )
    receiver_hospital_confirmed_by: Optional["HospitalUser"] = Relationship(
        back_populates="confirmed_blood_unit_movements",
        sa_relationship_kwargs={
            "foreign_keys": "[BloodUnitMovement.receiver_hospital_confirmed_by_id]"
        },
    )
    carrier: Optional["BloodbankUser"] = Relationship(
        sa_relationship_kwargs={"foreign_keys": "[BloodUnitMovement.carrier_id]"}
    )

    eagers: ClassVar[list] = [
        "unit",
        "from_bloodbank",
        "to_hospital",
        "requested_by",
        "sender_confirmed_by",
        "receiver_confirmed_by",
        "receiver_hospital_confirmed_by",
        "carrier",
    ]
