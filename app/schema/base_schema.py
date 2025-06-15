import uuid
from datetime import datetime
from typing import List, Optional, Union, Type
from pydantic import BaseModel, ConfigDict


def make_optional(model: Type[BaseModel]) -> Type[BaseModel]:
    """Dynamically make all fields in a Pydantic model optional."""
    annotations = {field: Optional[typ] for field, typ in model.__annotations__.items()}
    return type(f"Optional{model.__name__}", (model,), {"__annotations__": annotations})


class ModelBaseInfo(BaseModel):
    id: uuid.UUID
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(
        from_attributes=True
    )  # Replace `orm_mode=True` with `from_attributes`


class FindBase(BaseModel):
    ordering: Optional[str] = None
    page: Optional[int] = None
    page_size: Optional[Union[int, str]] = None
    join_by_and: Optional[bool] = None


class SearchOptions(FindBase):
    total_count: Optional[int] = None


class FindResult(BaseModel):
    items: Optional[List] = None
    search_options: Optional[SearchOptions] = None


class FindDateRange(BaseModel):
    created_at__lt: Optional[str] = None
    created_at__lte: Optional[str] = None
    created_at__gt: Optional[str] = None
    created_at__gte: Optional[str] = None


class Blank(BaseModel):
    pass
