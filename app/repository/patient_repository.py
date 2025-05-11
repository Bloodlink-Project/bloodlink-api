from contextlib import AbstractContextManager
from typing import Callable

from sqlmodel import Session
from app.model.patient import Patient
from app.repository.base_repository import BaseRepository


class PatientRepository(BaseRepository):
    def __init__(self, session_factory: Callable[..., AbstractContextManager[Session]]):
        self.session_factory = session_factory
        super().__init__(session_factory, Patient)
