from uuid import UUID
from sqlmodel import JSON, Field, Relationship
from app.model.base_model import BaseModel
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from app.model.user import BloodbankUser, HospitalUser
    from app.model.hospital import Hospital


class BaseRole(BaseModel):
    """Base Role model."""

    name: str = Field(..., max_length=255)

    """
    The permissions field is a dictionary that contains the permissions of the role.

    permissions: {
        "resource_1": ["read", "write", "delete"],
        "resource_2": ["read"]
    }
    """
    permissions: dict = Field(default_factory=dict, sa_type=JSON)


class BloodbankRole(BaseRole, table=True):
    """Bloodbank roles model."""

    __tablename__ = "bloodbank_roles"

    users: list["BloodbankUser"] = Relationship(back_populates="role")


class HospitalRole(BaseRole, table=True):
    """Hospital roles model."""

    __tablename__ = "hospital_roles"

    hospital_id: UUID = Field(..., foreign_key="hospitals.id")
    hospital: "Hospital" = Relationship(back_populates="roles")

    users: list["HospitalUser"] = Relationship(back_populates="role")
