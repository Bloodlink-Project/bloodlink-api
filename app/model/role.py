from typing import TYPE_CHECKING
from sqlmodel import Column, Field, JSON, Relationship
from app.model.base_model import BaseModel

if TYPE_CHECKING:
    from app.model.user import User


class Role(BaseModel, table=True):
    __tablename__ = "roles"

    name: str = Field(..., max_length=255)

    """
    The permissions field is a dictionary that contains the permissions of the role.

    permissions: {
        "resource_1": ["read", "write", "delete"],
        "resource_2": ["read"]
    }
    """
    permissions: dict = Field(default={}, sa_column=Column(JSON))
    users: list["User"] = Relationship(back_populates="role")
