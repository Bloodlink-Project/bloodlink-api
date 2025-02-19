from typing import Type, Optional
from pydantic import BaseModel

def make_optional(model: Type[BaseModel]) -> Type[BaseModel]:
    """Convert all fields in a Pydantic model to optional."""
    annotations = {field: Optional[typ] for field, typ in model.__annotations__.items()}
    return type(f"Optional{model.__name__}", (model,), {"__annotations__": annotations})

