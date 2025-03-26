from typing import Optional
from pydantic import BaseModel, Field, ConfigDict
from app.schema.base_schema import FindBase, ModelBaseInfo, SearchOptions


class BloodTestTypeBase(BaseModel):
    name: str = Field(..., max_length=255)

    model_config = ConfigDict(from_attributes=True)


class BloodTestType(ModelBaseInfo, BloodTestTypeBase):
    pass


class BloodTestTypeCreate(BloodTestTypeBase):
    pass


class BloodTestTypeUpdate(BaseModel):
    name: Optional[str] = Field(default=None, max_length=255)

    model_config = ConfigDict(from_attributes=True)


class FindBloodTestType(FindBase):
    name: Optional[str] = None


class FindBloodTestTypeResult(BaseModel):
    items: list[BloodTestType]
    search_options: SearchOptions
