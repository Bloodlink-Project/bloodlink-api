from typing import List, Optional, Union
import uuid
from pydantic import BaseModel, ConfigDict
from datetime import datetime

from app.model.enums import BloodGroup
from app.model.patient import Patient
from app.model.region import Region
from app.model.role import BloodbankRole, HospitalRole
from app.model.collection_center import CollectionCenter
from app.model.hospital import Hospital
from app.model.transfusion import Transfusion

from app.schema.base_schema import FindBase, ModelBaseInfo, SearchOptions


class BaseUser(BaseModel):
    id: uuid.UUID
    email: str
    first_name: Optional[str]
    last_name: Optional[str]
    is_active: bool
    is_superuser: bool
    gender: Optional[str] = None
    date_of_birth: Optional[datetime] = None

    phone_number: Optional[str]

    model_config = ConfigDict(
        from_attributes=True
    )  # Replace `orm_mode` with `from_attributes` in Pydantic v2


class User(ModelBaseInfo):
    email: str
    first_name: Optional[str]
    last_name: Optional[str]
    is_active: bool
    is_superuser: Optional[bool] = None
    role: Optional[Union[BloodbankRole, HospitalRole]] = None
    gender: Optional[str] = None
    date_of_birth: Optional[datetime] = None
    blood_group: Optional[BloodGroup] = None
    last_donation_date: Optional[datetime] = None
    is_eligible: Optional[bool] = None
    managed_collection_center: Optional["CollectionCenter"] = None
    hospital: Optional["Hospital"] = None
    administered_transfusions: Optional[List["Transfusion"]] = None

    phone_number: Optional[str]

    model_config = ConfigDict(from_attributes=True)


class BloodbankUser(ModelBaseInfo):
    first_name: Optional[str]
    last_name: Optional[str]
    gender: Optional[str] = None
    date_of_birth: Optional[datetime] = None
    phone_number: Optional[str]
    email: str
    is_superuser: Optional[bool] = None
    is_active: bool

    role: Optional[Union[BloodbankRole, HospitalRole]] = None
    region: Optional["Region"] = None
    collection_center: Optional["CollectionCenter"] = None
    managed_region: Optional["Region"] = None
    managed_collection_center: Optional["CollectionCenter"] = None

    model_config = ConfigDict(from_attributes=True)


class HospitalUser(ModelBaseInfo):
    first_name: Optional[str]
    last_name: Optional[str]
    gender: Optional[str] = None
    date_of_birth: Optional[datetime] = None
    phone_number: Optional[str]
    email: str
    is_active: bool
    is_superuser: Optional[bool] = None
    is_contact_person: Optional[bool] = None

    role: Optional[Union[BloodbankRole, HospitalRole]] = None
    hospital: Optional["Hospital"] = None
    administered_transfusions: Optional[List["Transfusion"]] = None

    model_config = ConfigDict(from_attributes=True)


class DonorPlain(ModelBaseInfo):
    email: str
    first_name: Optional[str]
    last_name: Optional[str]
    is_active: bool
    phone_number: Optional[str]
    blood_group: Optional[BloodGroup]
    last_donation_date: Optional[datetime]
    is_eligible: Optional[bool]
    gender: Optional[str]
    date_of_birth: Optional[datetime]
    streak: Optional[int] = 0
    max_streak: Optional[int] = 0


class Donor(ModelBaseInfo):
    email: str
    first_name: Optional[str]
    last_name: Optional[str]
    is_active: bool
    phone_number: Optional[str]
    blood_group: Optional[BloodGroup]
    last_donation_date: Optional[datetime]
    is_eligible: Optional[bool]
    gender: Optional[str]
    date_of_birth: Optional[datetime]
    patient: Optional[Patient]
    streak: Optional[int] = 0
    max_streak: Optional[int] = 0

    model_config = ConfigDict(from_attributes=True)


class CombinedUser(BaseModel):
    id: Optional[uuid.UUID] = None
    email: Optional[str] = None
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    is_active: Optional[bool] = None
    is_superuser: Optional[bool] = None
    is_contact_person: Optional[bool] = None

    gender: Optional[str] = None
    date_of_birth: Optional[datetime] = None
    phone_number: Optional[str] = None

    blood_group: Optional[BloodGroup] = None
    last_donation_date: Optional[datetime] = None
    is_eligible: Optional[bool] = None

    role: Optional[Union[BloodbankRole, HospitalRole]] = None
    region: Optional[Region] = None
    collection_center: Optional[CollectionCenter] = None
    managed_region: Optional[Region] = None
    managed_collection_center: Optional[CollectionCenter] = None
    administered_transfusions: Optional[List[Transfusion]] = None
    hospital: Optional[Hospital] = None
    patient: Optional[Patient] = None

    streak: Optional[int] = 0
    max_streak: Optional[int] = 0

    model_config = ConfigDict(from_attributes=True)


class FindUser(FindBase):
    email__eq: Optional[str] = None
    first_name__like: Optional[str] = None
    last_name__like: Optional[str] = None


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
    gender: Optional[str] = None
    date_of_birth: Optional[datetime] = None

    model_config = ConfigDict(from_attributes=True)


class UpdateHospitalStaff(BaseModel):
    email: Optional[str] = None
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    is_active: Optional[bool] = None
    phone_number: Optional[str] = None
    gender: Optional[str] = None
    date_of_birth: Optional[datetime] = None
    role_id: Optional[str] = None
    password: Optional[str] = None


class FindDonorResult(BaseModel):
    items: Optional[List[Donor]]
    search_options: Optional[SearchOptions]


class FindUserResult(BaseModel):
    items: Optional[List[User]]
    search_options: Optional[SearchOptions]


class FindBloodBankUserResult(BaseModel):
    items: Optional[List[BloodbankUser]]
    search_options: Optional[SearchOptions]
