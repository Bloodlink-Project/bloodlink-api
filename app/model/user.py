from typing import ClassVar, Optional
from sqlmodel import Field, Relationship

from app.model.base_model import BaseModel
from app.model.role import Role


class User(BaseModel, table=True):
    email: str = Field(unique=True)
    password: str = Field()
    user_token: str = Field(unique=True)

    name: str = Field(default=None, nullable=True)
    is_active: bool = Field(default=True)
    is_superuser: bool = Field(default=False)

    role_id: int = Field(default=None, nullable=True, foreign_key="roles.id")
    role: Optional[Role] = Relationship(back_populates="users")

    eagers: ClassVar[list] = ["role"]
