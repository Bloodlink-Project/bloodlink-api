import uuid
from datetime import datetime
from typing import Optional
from sqlalchemy import Column, String, Enum as SQLAlchemyEnum
from sqlmodel import Field, Relationship, func
from app.model.base_model import BaseModel
from app.model.enums import BloodGroup, HospitalStatus


class Hospital(BaseModel, table=True):
    __tablename__ = "hospitals"

    name: str = Field(..., max_length=255)
    email: str = Field(..., sa_column=Column(String(255), unique=True, index=True))
    password: str = Field(..., max_length=255)
    license_document: Optional[str] = Field(
        default=None, max_length=500, sa_column=Column(String(500), nullable=True)
    )
    location: Optional[str] = Field(
        default=None, max_length=255, sa_column=Column(String(255), nullable=True)
    )
    status: HospitalStatus = Field(
        default=HospitalStatus.pending,
        sa_column=Column(SQLAlchemyEnum(HospitalStatus), nullable=False),
    )

    inventories: list["HospitalInventory"] = Relationship(back_populates="hospital")
    blood_request_groups: list["BloodRequestGroup"] = Relationship(
        back_populates="hospital"
    )
    transfusions: list["Transfusion"] = Relationship(back_populates="hospital")


class HospitalInventory(BaseModel, table=True):
    __tablename__ = "hospital_inventories"

    hospital_id: uuid.UUID = Field(..., foreign_key="hospitals.id")
    blood_group: BloodGroup = Field(..., sa_column=Column(SQLAlchemyEnum(BloodGroup)))
    quantity: int = Field(default=0)

    hospital: Hospital = Relationship(back_populates="inventories")


class BloodRequestGroup(BaseModel, table=True):
    __tablename__ = "blood_request_groups"

    hospital_id: uuid.UUID = Field(..., foreign_key="hospitals.id")
    request_date: datetime = Field(default_factory=lambda: datetime.now(datetime.utc))

    status: str = Field(default="pending", max_length=50)

    hospital: Hospital = Relationship(back_populates="blood_request_groups")
    items: list["BloodRequestItem"] = Relationship(
        back_populates="group", sa_relationship_kwargs={"cascade": "all, delete-orphan"}
    )


class BloodRequestItem(BaseModel, table=True):
    __tablename__ = "blood_request_items"

    group_id: uuid.UUID = Field(..., foreign_key="blood_request_groups.id")
    blood_group: str = Field(..., max_length=3)
    quantity: int = Field(...)

    group: BloodRequestGroup = Relationship(back_populates="items")


class Transfusion(BaseModel, table=True):
    __tablename__ = "transfusions"

    hospital_id: uuid.UUID = Field(..., foreign_key="hospitals.id")
    blood_group: BloodGroup = Field(..., sa_column=Column(SQLAlchemyEnum(BloodGroup)))
    units_used: int = Field(...)
    usage_date: datetime = Field(...)

    hospital: Hospital = Relationship(back_populates="transfusions")
