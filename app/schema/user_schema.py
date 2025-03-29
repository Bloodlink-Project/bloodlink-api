from typing import List, Optional, Union
from pydantic import BaseModel, ConfigDict
from datetime import datetime

from app.model.enums import BloodGroup
from app.model.role import BloodbankRole, HospitalRole
from app.model.collection_center import CollectionCenter
from app.model.hospital import Hospital
from app.model.transfusion import Transfusion

from app.schema.base_schema import FindBase, ModelBaseInfo, SearchOptions


class BaseUser(BaseModel):
    email: str
    user_token: str
    first_name: Optional[str]
    last_name: Optional[str]
    is_active: bool
    is_superuser: bool
    role: Optional[Union[BloodbankRole, HospitalRole]]
    managed_collection_center: Optional["CollectionCenter"] = None
    hospital: Optional["Hospital"] = None
    administered_transfusions: Optional[List["Transfusion"]] = None

    phone_number: Optional[str]

    model_config = ConfigDict(
        from_attributes=True
    )  # Replace `orm_mode` with `from_attributes` in Pydantic v2


class User(ModelBaseInfo):
    email: str
    user_token: str
    first_name: Optional[str]
    last_name: Optional[str]
    is_active: bool
    is_superuser: Optional[bool] = None
    role: Optional[Union[BloodbankRole, HospitalRole]] = None
    blood_group: Optional[BloodGroup] = None
    last_donation_date: Optional[datetime] = None
    is_eligible: Optional[bool] = None
    managed_collection_center: Optional["CollectionCenter"] = None
    hospital: Optional["Hospital"] = None
    administered_transfusions: Optional[List["Transfusion"]] = None

    phone_number: Optional[str]

    model_config = ConfigDict(from_attributes=True)


class Donor(ModelBaseInfo):
    email: str
    user_token: str
    first_name: Optional[str]
    last_name: Optional[str]
    is_active: bool
    phone_number: Optional[str]
    blood_group: Optional[BloodGroup]
    last_donation_date: Optional[datetime]
    is_eligible: Optional[bool]

    model_config = ConfigDict(from_attributes=True)


class FindUser(FindBase):
    email__eq: Optional[str] = None


class UpsertDonor(BaseModel):
    email: Optional[str] = None
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    is_active: Optional[bool] = None
    phone_number: Optional[str] = None
    blood_group: Optional[BloodGroup] = None
    last_donation_date: Optional[datetime] = None
    is_eligible: Optional[bool] = None
    password: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)


class FindDonorResult(BaseModel):
    items: Optional[List[Donor]]
    search_options: Optional[SearchOptions]


class FindUserResult(BaseModel):
    items: Optional[List[User]]
    search_options: Optional[SearchOptions]
