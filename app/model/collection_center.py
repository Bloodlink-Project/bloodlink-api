import uuid
from typing import TYPE_CHECKING, ClassVar

from sqlalchemy import UniqueConstraint
from sqlmodel import Field, Relationship
from app.model.base_model import BaseModel

from app.model.campaign import Campaign
from app.model.region import Region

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
    latitude: float = Field(...)
    longitude: float = Field(...)
    is_active: bool = Field(default=True)
    opens_at: str = Field(default=None)
    closes_at: str = Field(default=None)

    manager_id: uuid.UUID = Field(..., foreign_key="bloodbank_users.id")
    region_id: uuid.UUID = Field(..., foreign_key="regions.id")

    manager: "BloodbankUser" = Relationship(
        back_populates="managed_collection_center",
        sa_relationship_kwargs={
            "uselist": False,
            "foreign_keys": "[CollectionCenter.manager_id]",
        },
    )
    region: "Region" = Relationship(back_populates="collection_centers")
    donations: list["Donation"] = Relationship(
        back_populates="collection_center",
        sa_relationship_kwargs={
            "foreign_keys": "[Donation.collection_center_id]",
        },
    )
    current_donations: list["Donation"] = Relationship(
        back_populates="current_collection_center",
        sa_relationship_kwargs={
            "foreign_keys": "[Donation.current_collection_center_id]",
        },
    )
    campaigns: list["Campaign"] = Relationship(back_populates="collection_center")
    staff: list["BloodbankUser"] = Relationship(
        back_populates="collection_center",
        sa_relationship_kwargs={
            "foreign_keys": "[BloodbankUser.collection_center_id]",
        },
    )

    __table_args__ = (
        UniqueConstraint("latitude", "longitude", name="unique_location"),
    )

    eagers: ClassVar[list] = ["region", "manager"]
