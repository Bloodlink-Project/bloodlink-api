from uuid import UUID
from contextlib import AbstractContextManager
from typing import Callable

from sqlalchemy.orm import Session

from app.model.user import User
from app.repository.base_repository import BaseRepository


class UserRepository(BaseRepository):
    def __init__(self, session_factory: Callable[..., AbstractContextManager[Session]]):
        self.session_factory = session_factory
        super().__init__(session_factory, User)

    def read_by_id(self, id: UUID, eager=True):
        return super().read_by_id(id, eager)

    def read_by_options(self, schema, eager=True):
        return super().read_by_options(schema, eager)
