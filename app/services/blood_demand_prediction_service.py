from app.repository.blood_demand_prediction_repository import (
    BloodDemandPredictionItemRepository,
    BloodDemandPredictionRepository,
)
from uuid import UUID
from app.services.base_service import BaseService


class BloodDemandPredictionService(BaseService):
    def __init__(
        self,
        blood_demand_prediction_repository: BloodDemandPredictionRepository,
    ):
        self.blood_demand_prediction_repository = blood_demand_prediction_repository
        super().__init__(blood_demand_prediction_repository)

    def get_by_hospital_id(self, hospital_id: UUID):
        return self.blood_demand_prediction_repository.get_by_hospital_id(hospital_id)


class BloodDemandPredictionItemService(BaseService):
    def __init__(
        self,
        blood_demand_prediction_item_repository: BloodDemandPredictionItemRepository,
    ):
        self.blood_demand_prediction_item_repository = (
            blood_demand_prediction_item_repository
        )
        super().__init__(blood_demand_prediction_item_repository)
