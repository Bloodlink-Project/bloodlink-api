from uuid import UUID
from contextlib import AbstractContextManager
from typing import Callable

from sqlalchemy.orm import Session

from app.model.user import BloodbankUser, DonorUser, HospitalUser
from app.repository.base_repository import BaseRepository


class BloodbankUserRepository(BaseRepository):
    def __init__(self, session_factory: Callable[..., AbstractContextManager[Session]]):
        self.session_factory = session_factory
        super().__init__(session_factory, BloodbankUser)

    def read_by_id(self, id: UUID, eager=True):
        return super().read_by_id(id, eager)

    def read_by_options(self, schema, eager=True):
        return super().read_by_options(schema, eager)


class HospitalUserRepository(BaseRepository):
    def __init__(self, session_factory: Callable[..., AbstractContextManager[Session]]):
        self.session_factory = session_factory
        super().__init__(session_factory, HospitalUser)

    def read_by_id(self, id: UUID, eager=True):
        return super().read_by_id(id, eager)

    def read_by_options(self, schema, eager=True):
        return super().read_by_options(schema, eager)


class DonorUserRepository(BaseRepository):
    def __init__(self, session_factory: Callable[..., AbstractContextManager[Session]]):
        self.session_factory = session_factory
        super().__init__(session_factory, DonorUser)

    def read_by_id(self, id: UUID, eager=True):
        return super().read_by_id(id, eager)

    def read_by_options(self, schema, eager=True):
        return super().read_by_options(schema, eager)
