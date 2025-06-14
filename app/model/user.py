"""User model module."""

from datetime import datetime
from typing import ClassVar, Optional
import uuid
from sqlalchemy import Column, Enum as SQLAlchemyEnum
from sqlmodel import Field, Relationship

from app.model.base_model import BaseModel
from app.model.enums import BloodGroup
from app.model.movement import BloodUnitMovement
from app.model.role import BloodbankRole, HospitalRole
from app.model.donation import Donation
from app.model.collection_center import CollectionCenter
from app.model.transfusion import Transfusion
from app.model.hospital import Hospital
from app.model.patient import Patient
from app.model.region import Region


class BaseUser(BaseModel):
    """
    BaseUser class is a base class for all user types in the application.
    """

    email: str = Field(unique=True)
    password: str = Field()

    user_token: str = Field(unique=True)

    first_name: str = Field(default=None, nullable=True)
    last_name: str = Field(default=None, nullable=True)
    gender: str = Field(default=None, nullable=True)
    date_of_birth: datetime = Field(default=None, nullable=True)
    phone_number: str = Field(default=None, nullable=True)

    is_active: bool = Field(default=True)


class BloodbankUser(BaseUser, table=True):
    """
    BloodbankUser class represents users in the blood bank system.

    On system startup, a default admin user is automatically generated on first start.
    This admin account has full permissions to manage the blood bank system, including
    creating new users and assigning roles to them.
    """

    __tablename__ = "bloodbank_users"

    role_id: uuid.UUID = Field(
        default=None, nullable=True, foreign_key="bloodbank_roles.id"
    )
    region_id: uuid.UUID = Field(default=None, nullable=True, foreign_key="regions.id")
    collection_center_id: uuid.UUID = Field(
        default=None, nullable=True, foreign_key="collection_centers.id"
    )

    role: Optional["BloodbankRole"] = Relationship(back_populates="users")
    managed_collection_center: Optional["CollectionCenter"] = Relationship(
        back_populates="manager",
        sa_relationship_kwargs={
            "uselist": False,
            "foreign_keys": "[CollectionCenter.manager_id]",
        },
    )

    collection_center: Optional["CollectionCenter"] = Relationship(
        back_populates="staff",
        sa_relationship_kwargs={"foreign_keys": "[BloodbankUser.collection_center_id]"},
    )

    region: Optional["Region"] = Relationship(
        back_populates="staff",
        sa_relationship_kwargs={"foreign_keys": "[BloodbankUser.region_id]"},
    )
    managed_region: Optional["Region"] = Relationship(
        back_populates="director",
        sa_relationship_kwargs={
            "uselist": False,
            "foreign_keys": "[Region.director_id]",
        },
    )

    # Superuser can perform all actions, there should always be at least one superuser in the system
    is_superuser: bool = Field(default=False)

    requested_blood_units: list["BloodUnitMovement"] = Relationship(
        back_populates="requested_by",
        sa_relationship_kwargs={"foreign_keys": "[BloodUnitMovement.requested_by_id]"},
    )

    sender_confirmed_blood_units: list["BloodUnitMovement"] = Relationship(
        back_populates="sender_confirmed_by",
        sa_relationship_kwargs={
            "foreign_keys": "[BloodUnitMovement.sender_confirmed_by_id]"
        },
    )

    receiver_confirmed_blood_units: list["BloodUnitMovement"] = Relationship(
        back_populates="receiver_confirmed_by",
        sa_relationship_kwargs={
            "foreign_keys": "[BloodUnitMovement.receiver_confirmed_by_id]"
        },
    )

    carried_blood_units: list["BloodUnitMovement"] = Relationship(
        back_populates="carrier",
        sa_relationship_kwargs={"foreign_keys": "[BloodUnitMovement.carrier_id]"},
    )

    eagers: ClassVar[list] = [
        "role",
        "managed_collection_center",
        "managed_region",
        "region",
        "collection_center",
    ]


class HospitalUser(BaseUser, table=True):
    """
    HospitalUser class is a model for hospital users.

    The first hospital user created will be assigned the admin role. The admin role
    has all the permissions to manage the hospital account. The admin can create new
    users and assign roles to perform action on behalf of the hospital.
    """

    __tablename__ = "hospital_users"

    role_id: uuid.UUID = Field(
        default=None, nullable=True, foreign_key="hospital_roles.id"
    )
    hospital_id: uuid.UUID = Field(
        default=None, nullable=True, foreign_key="hospitals.id"
    )

    administered_transfusions: list["Transfusion"] = Relationship(
        back_populates="medical_staff",
    )
    role: Optional[HospitalRole] = Relationship(
        back_populates="users",
    )
    hospital: "Hospital" = Relationship(
        back_populates="staff",
    )

    is_contact_person: bool = Field(default=False)

    # Hospital superuser can perform all actions related to hospital, there should always be at least one superuser per hospital
    is_superuser: bool = Field(default=False)

    confirmed_blood_unit_movements: list["BloodUnitMovement"] = Relationship(
        back_populates="receiver_hospital_confirmed_by",
        sa_relationship_kwargs={
            "foreign_keys": "[BloodUnitMovement.receiver_hospital_confirmed_by_id]"
        },
    )

    eagers: ClassVar[list] = ["role", "hospital", "administered_transfusions"]


class DonorUser(BaseUser, table=True):
    """
    DonorUser class is a model for blood donors.
    """

    __tablename__ = "donor_users"

    blood_group: BloodGroup = Field(
        default=None,
        sa_column=Column(
            SQLAlchemyEnum(
                BloodGroup,
                values_callable=lambda x: [e.value for e in x],
            ),
            nullable=True,
        ),
    )
    last_donation_date: datetime = Field(default=None, nullable=True)
    is_eligible: bool = Field(default=None, nullable=True)

    patient_id: uuid.UUID = Field(
        default=None, nullable=True, foreign_key="patients.id"
    )

    patient: Optional["Patient"] = Relationship(
        back_populates="user_info",
        sa_relationship_kwargs={"uselist": False},
    )
    donations: list["Donation"] = Relationship(back_populates="donor")
    streak: int = Field(default=0)
    max_streak: int = Field(default=0)

    eagers: ClassVar[list] = ["donations", "patient"]
