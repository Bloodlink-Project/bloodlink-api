from datetime import datetime
from typing import Optional
from uuid import UUID
from pydantic import BaseModel, Field, ConfigDict
from app.schema.base_schema import FindBase, ModelBaseInfo, SearchOptions
from app.schema.donation import DonationBase


class BloodTestTypeBase(BaseModel):
    name: str = Field(..., max_length=255)
    fields: dict = Field(default={})

    model_config = ConfigDict(from_attributes=True)


class BloodTestType(ModelBaseInfo, BloodTestTypeBase):
    pass


class BloodTestTypeCreate(BloodTestTypeBase):
    pass


class BloodTestTypeUpdate(BaseModel):
    name: Optional[str] = Field(default=None, max_length=255)
    fields: Optional[dict] = Field(default=None)

    model_config = ConfigDict(from_attributes=True)


class FindBloodTestType(FindBase):
    name: Optional[str] = None
    name__like: Optional[str] = None


class FindBloodTestTypeResult(BaseModel):
    items: list[BloodTestType]
    search_options: SearchOptions


class BloodTestBase(BaseModel):
    tested_at: datetime = Field(...)
    result: dict = Field(default={})
    test_type_id: UUID = Field(...)
    donation_id: UUID = Field(...)

    model_config = ConfigDict(from_attributes=True)


class BloodTest(ModelBaseInfo, BloodTestBase):
    test_type: BloodTestTypeBase
    donation: DonationBase


class BloodTestCreate(BloodTestBase):
    pass


class BloodTestUpdate(BaseModel):
    tested_at: Optional[datetime] = None
    result: Optional[dict] = None
    test_type_id: Optional[UUID] = None
    donation_id: Optional[UUID] = None

    model_config = ConfigDict(from_attributes=True)


class FindBloodTest(FindBase):
    tested_at__gt: Optional[datetime] = None
    tested_at__lt: Optional[datetime] = None
    test_type_id__eq: Optional[UUID] = None
    donation_id__eq: Optional[UUID] = None


class FindBloodTestResult(BaseModel):
    items: list[BloodTest]
    search_options: SearchOptions
