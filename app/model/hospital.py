"""Hospital model module."""

from typing import Optional, TYPE_CHECKING

from sqlalchemy import Column, Enum as SQLAlchemyEnum
from sqlmodel import Field, Relationship
from app.model.base_model import BaseModel
from app.model.blood_demand_predction import BloodDemandPredictionItem
from app.model.blood_request import BloodRequest
from app.model.enums import HospitalAccountStatus
from app.model.transfusion import Transfusion

if TYPE_CHECKING:
    from app.model.user import HospitalUser
    from app.model.role import HospitalRole
    from app.model.blood_unit import BloodUnit
    from app.model.patient import Patient


class Hospital(BaseModel, table=True):
    """
    Hospital represents an organization that can request blood from the blood bank.

    Hospital users and roles are associated with this model. Admin users can manage
    hospital users and roles.
    """

    __tablename__ = "hospitals"

    name: str = Field(..., max_length=255)
    license_document: Optional[str] = Field(default=None, max_length=500, nullable=True)
    location: Optional[str] = Field(default=None, max_length=255, nullable=True)
    status: HospitalAccountStatus = Field(
        default=HospitalAccountStatus.PENDING,
        sa_column=Column(SQLAlchemyEnum(HospitalAccountStatus), nullable=False),
    )
    client_id: Optional[str] = Field(default=None, max_length=255, nullable=True)
    fhir_url: Optional[str] = Field(default=None, max_length=255, nullable=True)

    units: list["BloodUnit"] = Relationship(back_populates="current_hospital")
    blood_requests: list["BloodRequest"] = Relationship(back_populates="hospital")
    blood_demand_prediction_items: list["BloodDemandPredictionItem"] = Relationship(
        back_populates="hospital",
    )
    transfusions: list["Transfusion"] = Relationship(back_populates="hospital")
    staff: list["HospitalUser"] = Relationship(back_populates="hospital")
    roles: list["HospitalRole"] = Relationship(back_populates="hospital")
    patients: list["Patient"] = Relationship(back_populates="hospital")
