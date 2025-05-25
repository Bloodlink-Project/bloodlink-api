from contextlib import AbstractContextManager
from typing import Callable

from sqlmodel import Session
from app.model.appointment import Appointment
from app.repository.base_repository import BaseRepository


class AppointmentRepository(BaseRepository):
    def __init__(self, session_factory: Callable[..., AbstractContextManager[Session]]):
        self.session_factory = session_factory
        super().__init__(session_factory, Appointment)