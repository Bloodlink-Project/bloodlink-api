from typing import ClassVar, TYPE_CHECKING
import uuid
from sqlmodel import Field, Relationship
from app.model.base_model import BaseModel

if TYPE_CHECKING:
    from app.model.collection_center import CollectionCenter
    from app.model.user import BloodbankUser
    from app.model.blood_unit import BloodUnit
    from app.model.donation import Donation


class Region(BaseModel, table=True):
    """
    Region represents a bloodbank.
    """

    __tablename__ = "regions"

    name: str = Field(..., max_length=255, unique=True)
    code: str = Field(..., max_length=10, unique=True)
    phone_number: str = Field(..., max_length=20)
    address: str = Field(..., max_length=255)
    director_id: uuid.UUID = Field(default=None, foreign_key="bloodbank_users.id")

    director: "BloodbankUser" = Relationship(
        back_populates="managed_region",
        sa_relationship_kwargs={
            "uselist": False,
            "foreign_keys": "[Region.director_id]",
        },
    )
    collection_centers: list["CollectionCenter"] = Relationship(back_populates="region")
    staff: list["BloodbankUser"] = Relationship(
        back_populates="region",
        sa_relationship_kwargs={
            "foreign_keys": "[BloodbankUser.region_id]",
        },
    )

    units: list["BloodUnit"] = Relationship(back_populates="current_bloodbank")
    current_donations: list["Donation"] = Relationship(
        back_populates="current_bloodbank"
    )

    eagers: ClassVar[list] = [
        "director",
        "collection_centers",
        "staff",
    ]
