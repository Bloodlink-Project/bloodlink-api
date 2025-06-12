from app.repository.blood_demand_prediction_repository import (
    BloodDemandPredictionItemRepository,
    BloodDemandPredictionRepository,
)

from app.services.base_service import BaseService


class BloodDemandPredictionService(BaseService):
    def __init__(
        self,
        blood_demand_prediction_respository: BloodDemandPredictionRepository,
    ):
        self.blood_demand_prediction_respository = blood_demand_prediction_respository
        super().__init__(blood_demand_prediction_respository)


class BloodDemandPredictionItemService(BaseService):
    def __init__(
        self,
        blood_demand_prediction_item_respository: BloodDemandPredictionItemRepository,
    ):
        self.blood_demand_prediction_item_respository = blood_demand_prediction_item_respository
        super().__init__(blood_demand_prediction_item_respository)

