from contextlib import AbstractContextManager
from typing import Callable, TypeVar
from uuid import UUID

from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.core.security import get_password_hash
from app.model.hospital import Hospital
from app.model.user import HospitalUser
from app.repository.base_repository import BaseRepository
from app.repository.user_repository import HospitalUserRepository
from app.util.hash import get_rand_hash

T = TypeVar("T", bound=BaseModel)


class HospitalRepository(BaseRepository):
    def __init__(
        self,
        hospital_user_repository: HospitalUserRepository,
        session_factory: Callable[..., AbstractContextManager[Session]],
    ):
        self.session_factory = session_factory
        self.hospital_user_repository = hospital_user_repository
        super().__init__(session_factory, Hospital)

    def add_staff(self, hospital_id: UUID, hospital_user: HospitalUser) -> Hospital:
        user_token = get_rand_hash()
        user = HospitalUser(
            email=hospital_user.email,
            first_name=hospital_user.first_name,
            last_name=hospital_user.last_name,
            is_superuser=False,
            is_active=True,
            user_token=user_token,
            hospital_id=hospital_id,
        )
        user.password = get_password_hash(hospital_user.password)
        created_user = self.hospital_user_repository.create(user)
        delattr(created_user, "password")
        return created_user
