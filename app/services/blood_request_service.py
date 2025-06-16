from uuid import UUID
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

    def approve_request(self, id: UUID):
        return self.blood_request_repository.approve_request(id)

    def reject_request(self, id: UUID):
        return self.blood_request_repository.reject_request(id)


class BloodRequestItemService(BaseService):
    def __init__(
        self,
        blood_request_item_repository: BloodRequestItemRepository,
    ):
        self.blood_request_item_repository = blood_request_item_repository
        super().__init__(blood_request_item_repository)


class BloodResponseService(BaseService):
    def __init__(self, blood_response_repository):
        self.blood_response_repository = blood_response_repository
        super().__init__(blood_response_repository)
