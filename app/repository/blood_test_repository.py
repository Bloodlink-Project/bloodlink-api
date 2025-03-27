from contextlib import AbstractContextManager
from typing import Callable

from sqlalchemy.orm import Session

from app.model.blood_test import BloodTest, BloodTestType
from app.repository.base_repository import BaseRepository


class BloodTestRepository(BaseRepository):
    def __init__(self, session_factory: Callable[..., AbstractContextManager[Session]]):
        self.session_factory = session_factory
        super().__init__(session_factory, BloodTest)

class BloodTestTypeRepository(BaseRepository):
    def __init__(self, session_factory: Callable[..., AbstractContextManager[Session]]):
        self.session_factory = session_factory
        super().__init__(session_factory, BloodTestType)
