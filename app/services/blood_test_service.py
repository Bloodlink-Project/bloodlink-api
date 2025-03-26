from app.repository.blood_test_repository import BloodTestTypeRepository
from app.services.base_service import BaseService


class BloodTestTypeService(BaseService):
    def __init__(self, blood_test_type_repository: BloodTestTypeRepository):
        self.blood_test_type_repository = blood_test_type_repository
        super().__init__(blood_test_type_repository)
