from app.repository.role_repository import (
    BloodbankRoleRepository,
    HospitalRoleRepository,
)
from app.services.base_service import BaseService


class BloodbankRoleService(BaseService):
    def __init__(self, role_repository: BloodbankRoleRepository):
        self.role_repository = role_repository
        super().__init__(role_repository)


class HospitalRoleService(BaseService):
    def __init__(self, role_repository: HospitalRoleRepository):
        self.role_repository = role_repository
        super().__init__(role_repository)
