from typing import Optional
from pydantic import BaseModel, ConfigDict, field_serializer
from datetime import datetime
from uuid import UUID

from app.schema.base_schema import ModelBaseInfo


class FormQuestionBase(BaseModel):
    question: str
    options: list[str] | None = None
    question_type: str
    appointment_required: bool = False


class FormQuestionCreate(FormQuestionBase):
    pass

class FormQuestionUpdate(FormQuestionBase):
    question: str | None = None
    options: list[str] | None = None
    question_type: str | None = None
    appointment_required: bool | None = False

class FormQuestionRead(ModelBaseInfo, FormQuestionBase):
    model_config = ConfigDict(from_attributes=True)

class FormQuestionFilter(BaseModel):
    question: Optional[str] = None
    question_type: Optional[str] = None
    appointment_required: Optional[bool] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None


# FormAnswer Schema
class FormAnswerBase(BaseModel):
    donor_id: UUID
    question_id: UUID
    value: str

class FormAnswerCreate(FormAnswerBase):
    pass

class FormAnswerUpdate(BaseModel):
    donor_id: Optional[UUID] = None
    question_id: Optional[UUID] = None
    value: Optional[str] = None

class FormAnswerRead(FormAnswerBase):
    id: UUID
    donor_id: UUID
    question_id: UUID
    value: str
    question: Optional["FormQuestionRead"] = None

    model_config = ConfigDict(from_attributes=True)

    @field_serializer("id", "donor_id", "question_id")
    def serialize_uuid(self, value: UUID) -> str:
        return str(value)
    
class FormAnswerFilter(BaseModel):
    donor_id: Optional[UUID] = None
    question_id: Optional[UUID] = None
    value: Optional[str] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None