import uuid
from typing import ClassVar, Optional, TYPE_CHECKING
from datetime import datetime
from sqlalchemy import Column, Enum as SQLAlchemyEnum
from sqlmodel import Field, Relationship
from app.model.base_model import BaseModel
from app.model.enums import BloodGroup

if TYPE_CHECKING:
    from app.model.user import HospitalUser
    from app.model.blood_unit import BloodUnit
    from app.model.hospital import Hospital
    from app.model.patient import Patient


class Transfusion(BaseModel, table=True):
    """
    Transfusion represents a blood transfusion administered to patient at a hospital.
    """

    __tablename__ = "transfusions"

    blood_group: BloodGroup = Field(
        ...,
        sa_column=Column(
            SQLAlchemyEnum(
                BloodGroup,
                values_callable=lambda x: [e.value for e in x],
            )
        ),
    )

    usage_date: datetime = Field(...)
    notes: Optional[str] = Field(default=None, max_length=500)

    patient_id: uuid.UUID = Field(..., foreign_key="patients.id")
    hospital_id: uuid.UUID = Field(..., foreign_key="hospitals.id")
    medical_staff_id: uuid.UUID = Field(..., foreign_key="hospital_users.id")

    patient: "Patient" = Relationship(back_populates="transfusions")
    hospital: "Hospital" = Relationship(back_populates="transfusions")
    medical_staff: "HospitalUser" = Relationship(
        back_populates="administered_transfusions"
    )
    units: list["BloodUnit"] = Relationship(back_populates="transfusion")

    eagers: ClassVar[list] = ["patient", "hospital", "medical_staff", "units"]
