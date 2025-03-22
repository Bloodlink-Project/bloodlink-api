import uuid
from typing import TYPE_CHECKING

from sqlmodel import Field, Relationship
from app.model.base_model import BaseModel

if TYPE_CHECKING:
    from app.model.user import BloodbankUser
    from app.model.donation import Donation


class CollectionCenter(BaseModel, table=True):
    """
    Collection center managed by bloodbank where blood donations are collected.
    """

    __tablename__ = "collection_centers"

    name: str = Field(default=None)
    location: str = Field(default=None)
    contact: str = Field(default=None)

    manager_id: uuid.UUID = Field(..., foreign_key="bloodbank_users.id")

    manager: "BloodbankUser" = Relationship(
        back_populates="managed_collection_center",
        sa_relationship_kwargs={"uselist": False},
    )
    donations: list["Donation"] = Relationship(back_populates="collection_center")
