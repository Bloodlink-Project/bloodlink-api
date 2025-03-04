from app.repository.hospital_repository import HospitalRepository
from app.services.base_service import BaseService


class HospitalService(BaseService):
    def __init__(self, hospital_repository: HospitalRepository):
        self.hospital_repository = hospital_repository
        super().__init__(hospital_repository)