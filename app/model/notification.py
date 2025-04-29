from sqlalchemy import Column
from sqlalchemy import Enum as SQLAlchemyEnum
from app.model.enums import NotificatonStatus
from sqlmodel import Field, Relationship
import uuid
from app.model.base_model import BaseModel

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from app.model.user import DonorUser


class Notification(BaseModel, table=True):
    __tablename__ = "notifications"
    recipient_id: uuid.UUID = Field(..., foreign_key="donor_users.id")
    message: str = Field(..., max_length=500)
    status: NotificatonStatus = Field(
        default=NotificatonStatus.PENDING,
        sa_column=Column(
            SQLAlchemyEnum(
                NotificatonStatus,
                values_callable=lambda x: [e.value for e in x],
            )
        ),
    )
    recipient: "DonorUser" = Relationship(back_populates=None)
   
