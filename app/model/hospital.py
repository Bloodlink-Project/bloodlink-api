import uuid
from typing import Optional
from sqlalchemy import Column, String, Enum as SQLAlchemyEnum
from sqlmodel import Field, Relationship
from app.model.base_model import BaseModel
from app.model.blood_request import BloodRequestGroup
from app.model.enums import BloodGroup, HospitalStatus
from app.model.transfusion import Transfusion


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






