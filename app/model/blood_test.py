import uuid
from datetime import datetime
from typing import ClassVar

from sqlalchemy import Column
from sqlmodel import Field, Relationship, JSON

from app.model.base_model import BaseModel
from app.model.donation import Donation


class BloodTest(BaseModel, table=True):
    """
    Records the results of various tests conducted on donated blood.
    """

    __tablename__ = "blood_tests"

    tested_at: datetime = Field(...)

    result: dict = Field(default={}, sa_column=Column(JSON))
    test_type_id: uuid.UUID = Field(..., foreign_key="blood_test_types.id")
    donation_id: uuid.UUID = Field(..., foreign_key="donations.id")

    test_type: "BloodTestType" = Relationship(back_populates="blood_tests")
    donation: "Donation" = Relationship(back_populates="blood_tests")

    eagers: ClassVar[list] = ["test_type", "donation"]


class BloodTestType(BaseModel, table=True):
    """
    Possible test types that can be performed on donated blood.
    """

    __tablename__ = "blood_test_types"

    name: str = Field(..., unique=True)
    fields: dict = Field(default={}, sa_column=Column(JSON))
    blood_tests: list["BloodTest"] = Relationship(back_populates="test_type")
