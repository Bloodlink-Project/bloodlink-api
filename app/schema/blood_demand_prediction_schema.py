from datetime import datetime
from typing import List
from uuid import UUID
from pydantic import BaseModel, Field, ConfigDict
from app.model.enums import BloodGroup
from app.schema.base_schema import ModelBaseInfo, FindBase, SearchOptions


class BloodDemandPredictionItemBase(BaseModel):
    hospital_id: UUID
    blood_group: BloodGroup
    dates: List[datetime]
    predicted_units: List[float]

    model_config = ConfigDict(from_attributes=True)


class BloodDemandPredictionItem(ModelBaseInfo, BloodDemandPredictionItemBase):
    id: UUID
    prediction_id: UUID


class BloodDemandPredictionBase(BaseModel):
    prediction_date: datetime = Field(default_factory=datetime.utcnow)
    temperature: float = Field(..., ge=-50, le=50)
    events: int = Field(default=0)

    items: List[BloodDemandPredictionItemBase]

    model_config = ConfigDict(from_attributes=True)


class BloodDemandPredictionCreate(BloodDemandPredictionBase):
    pass


class BloodDemandPredictionUpdate(BaseModel):
    prediction_date: datetime = Field(default_factory=datetime.utcnow)
    model_config = ConfigDict(from_attributes=True)


class BloodDemandPrediction(ModelBaseInfo, BloodDemandPredictionBase):
    id: UUID
    items: List[BloodDemandPredictionItem]


class FindBloodDemandPrediction(FindBase):
    hospital_id__eq: UUID | None = None
    prediction_date__gt: datetime | None = None
    prediction_date__lt: datetime | None = None
    ordering: str = "-prediction_date"


class FindBloodDemandPredictionResult(BaseModel):
    items: List[BloodDemandPrediction]
    search_options: SearchOptions
