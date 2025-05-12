from typing import ClassVar, Optional, TYPE_CHECKING
import uuid
from datetime import datetime
from sqlmodel import Field, Relationship
from app.model.base_model import BaseModel


if TYPE_CHECKING:
    from app.model.transfusion import Transfusion
    from app.model.user import DonorUser
    from app.model.hospital import Hospital


class Patient(BaseModel, table=True):
    """
    Represents a patient in the system.
    """

    __tablename__ = "patients"

    first_name: str = Field(..., max_length=255)
    last_name: str = Field(..., max_length=255)
    date_of_birth: Optional[datetime] = Field(default=None, nullable=True)
    gender: Optional[str] = Field(default=None, max_length=10)
    phone_number: Optional[str] = Field(default=None, max_length=15, nullable=True)
    emr_id: Optional[str] = Field(default=None, max_length=255, nullable=True)

    hospital_id: uuid.UUID = Field(..., foreign_key="hospitals.id")

    hospital: Optional["Hospital"] = Relationship(
        back_populates="patients", sa_relationship_kwargs={"uselist": False}
    )
    transfusions: list["Transfusion"] = Relationship(back_populates="patient")
    user_info: Optional["DonorUser"] = Relationship(
        back_populates="patient", sa_relationship_kwargs={"uselist": False}
    )

    eagers: ClassVar[list] = ["transfusions", "hospital", "user_info"]
