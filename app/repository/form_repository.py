from contextlib import AbstractContextManager
from typing import Callable
from sqlalchemy.orm import Session
from app.model.form import FormAnswer, FormQuestion
from app.repository.base_repository import BaseRepository


class FormQuestionRepository(BaseRepository):
    def __init__(self, session_factory: Callable[..., AbstractContextManager[Session]]):
        self.session_factory = session_factory
        super().__init__(session_factory, FormQuestion)


class FormAnswerRepository(BaseRepository):
    def __init__(self, session_factory: Callable[..., AbstractContextManager[Session]]):
        self.session_factory = session_factory
        super().__init__(session_factory, FormAnswer)