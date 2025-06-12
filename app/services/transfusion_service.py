from app.repository.transfusion_repository import TransfusionRepository
from app.services.base_service import BaseService


class TransfusionService(BaseService):
    def __init__(self, transfusion_repository: TransfusionRepository):
        self.transfusion_repository = transfusion_repository
        super().__init__(transfusion_repository)

    def get_transfusions_by_donor_id(self, donor_id: str):
        """
        Retrieve all transfusions associated with a specific donor ID.
        """
        return self.transfusion_repository.get_transfusions_by_donor_id(donor_id)
