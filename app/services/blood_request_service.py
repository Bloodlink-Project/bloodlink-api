from app.repository.blood_request_repository import (
    BloodRequestItemRepository,
    BloodRequestRepository,
)
from app.services.base_service import BaseService


class BloodRequestService(BaseService):
    def __init__(
        self,
        blood_request_repository: BloodRequestRepository,
    ):
        self.blood_request_repository = blood_request_repository
        super().__init__(blood_request_repository)


class BloodRequestItemService(BaseService):
    def __init__(
        self,
        blood_request_item_repository: BloodRequestItemRepository,
    ):
        self.blood_request_item_repository = blood_request_item_repository
        super().__init__(blood_request_item_repository)
