from typing import List, Optional, Union
from pydantic import BaseModel, ConfigDict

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


class User(ModelBaseInfo, BaseUser):
    pass


class FindUser(FindBase):
    email__eq: Optional[str] = None


class UpsertUser(BaseUser):
    pass


class FindUserResult(BaseModel):
    items: Optional[List[User]]
    search_options: Optional[SearchOptions]
