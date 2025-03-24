from contextlib import AbstractContextManager
from typing import Callable

from sqlalchemy.orm import Session

from app.model.role import BloodbankRole, HospitalRole
from app.repository.base_repository import BaseRepository


class BloodbankRoleRepository(BaseRepository):
    def __init__(self, session_factory: Callable[..., AbstractContextManager[Session]]):
        self.session_factory = session_factory
        super().__init__(session_factory, BloodbankRole)


class HospitalRoleRepository(BaseRepository):
    def __init__(self, session_factory: Callable[..., AbstractContextManager[Session]]):
        self.session_factory = session_factory
        super().__init__(session_factory, HospitalRole)
