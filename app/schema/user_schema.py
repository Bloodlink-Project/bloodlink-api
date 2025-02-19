from typing import List, Optional
from pydantic import BaseModel, ConfigDict

from app.schema.base_schema import FindBase, ModelBaseInfo, SearchOptions

class BaseUser(BaseModel):
    email: str
    user_token: str
    name: str
    is_active: bool
    is_superuser: bool

    model_config = ConfigDict(from_attributes=True)  # Replace `orm_mode` with `from_attributes` in Pydantic v2


class BaseUserWithPassword(BaseUser):
    password: str


class User(ModelBaseInfo, BaseUser): 
    pass


class FindUser(FindBase, BaseUser):
    email__eq: str


class UpsertUser(BaseUser):
    pass


class FindUserResult(BaseModel):
    founds: Optional[List[User]]
    search_options: Optional[SearchOptions]
