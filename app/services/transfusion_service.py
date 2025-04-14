from app.repository.transfusion_repository import TransfusionRepository
from app.services.base_service import BaseService


class TransfusionService(BaseService):
    def __init__(self, transfusion_repository: TransfusionRepository):
        self.transfusion_repository = transfusion_repository
        super().__init__(transfusion_repository)
