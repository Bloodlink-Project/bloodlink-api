from typing import TYPE_CHECKING, ClassVar
from sqlalchemy import JSON, Column
from sqlalchemy import Enum as SQLAlchemyEnum
from app.model.enums import BloodGroup
from app.model.base_model import BaseModel
from sqlmodel import Field, Relationship
import uuid
from datetime import datetime


if TYPE_CHECKING:
    from app.model.hospital import Hospital


class BloodDemandPrediction(BaseModel, table=True):
    __tablename__ = "blood_demand_predictions"

    prediction_date: datetime = Field(default_factory=datetime.utcnow)
    temprature: float = Field(..., ge=-50, le=50)
    events: int = Field(default=0)
    items: list["BloodDemandPredictionItem"] = Relationship(
        back_populates="prediction",
        sa_relationship_kwargs={"cascade": "all, delete-orphan"},
    )

    eagers: ClassVar[list] = ["items"]


class BloodDemandPredictionItem(BaseModel, table=True):
    __tablename__ = "blood_demand_prediction_items"

    prediction_id: uuid.UUID = Field(..., foreign_key="blood_demand_predictions.id")
    hospital_id: uuid.UUID = Field(..., foreign_key="hospitals.id")
    hospital_name: str = Field(default=None)
    blood_group: BloodGroup = Field(
        ...,
        sa_column=Column(
            SQLAlchemyEnum(
                BloodGroup,
                values_callable=lambda x: [e.value for e in x],
            )
        ),
    )
    dates: list[datetime] = Field(..., sa_column=Column(JSON))
    predicted_units: list[float] = Field(..., sa_column=Column(JSON))

    prediction: "BloodDemandPrediction" = Relationship(back_populates="items")
    hospital: "Hospital" = Relationship(back_populates="blood_demand_prediction_items")
