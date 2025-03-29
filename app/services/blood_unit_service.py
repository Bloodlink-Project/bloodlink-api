from app.repository.blood_unit_repository import BloodUnitRepository
from app.services.base_service import BaseService


class BloodUnitService(BaseService):
    def __init__(self, blood_unit_repository: BloodUnitRepository):
        self.blood_unit_repository = blood_unit_repository
        super().__init__(blood_unit_repository)
