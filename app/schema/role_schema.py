from uuid import UUID
from typing import List, Optional
from pydantic import ConfigDict, Field
from pydantic import BaseModel
from app.schema.base_schema import FindBase, ModelBaseInfo, SearchOptions


class BaseRole(BaseModel):
    name: str
    permissions: Optional[dict] = {}

    model_config = ConfigDict(from_attributes=True)


class Role(ModelBaseInfo, BaseRole):
    pass


class HospitalRole(ModelBaseInfo, BaseRole):
    hospital_id: UUID

    model_config = ConfigDict(from_attributes=True)


class RoleCreate(BaseModel):
    name: str = Field(..., min_length=3, max_length=255)
    permissions: Optional[dict] = {}


class FindRole(FindBase):
    name__eq: Optional[str] = None
    name__like: Optional[str] = None


class FindHospitalRole(FindBase):
    name__eq: Optional[str] = None
    name__like: Optional[str] = None
    hospital_id__eq: Optional[str] = None


class FindRoleResult(BaseModel):
    items: Optional[List[Role]]
    search_options: Optional[SearchOptions]


class FindHospitalRoleResult(BaseModel):
    items: Optional[List[HospitalRole]]
    search_options: Optional[SearchOptions]


class RoleUpdate(BaseModel):
    name: Optional[str] = Field(default=None, min_length=3, max_length=255)
    permissions: Optional[dict] = None
    hospital_id: Optional[UUID] = None

    model_config = ConfigDict(from_attributes=True)


class HospitalRoleCreate(BaseModel):
    name: str = Field(..., min_length=3, max_length=255)
    permissions: Optional[dict] = {}
    hospital_id: Optional[UUID] = None

    model_config = ConfigDict(from_attributes=True)
