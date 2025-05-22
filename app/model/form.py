from typing import ClassVar
import uuid
from sqlalchemy import Column, UniqueConstraint
from sqlalchemy.dialects.postgresql import JSONB
from sqlmodel import Field, Relationship
from app.model.base_model import BaseModel


class FormQuestion(BaseModel, table=True):
    """
    The question entity represents a question in a form that can be answered by donors.
    """
    __tablename__ = "form_questions"

    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    question: str = Field(...)
    options: list[str] | None = Field(default=None, sa_column=Column(JSONB))
    question_type: str = Field(...)  # e.g., "text", "boolean", "multiple_choice"
    appointment_required: bool = Field(default=False)



class FormAnswer(BaseModel, table=True):
    """
    The answer entity represents a response to a question in a form.
    """
    __tablename__ = "form_answers"
    __table_args__ = (UniqueConstraint("donor_id", "question_id"),)

    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    donor_id: uuid.UUID = Field(..., foreign_key="donor_users.id")
    question_id: uuid.UUID = Field(..., foreign_key="form_questions.id")
    value: str = Field(...)

    # eager loading
    
    question: "FormQuestion" = Relationship()
    eagers: ClassVar[list] = ["question"]
    
    

    
