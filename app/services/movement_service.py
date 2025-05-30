from uuid import UUID
from app.repository.blood_unit_repository import BloodUnitRepository
from app.repository.movement_repository import DonationMovementRepository
from app.services.base_service import BaseService


class MovementService(BaseService):
    def __init__(self, movement_repository):
        self.movement_repository = movement_repository
        super().__init__(movement_repository)

    def sender_confirmation(self, tracking_id: UUID, confirmed_by_id: UUID):
        return self.movement_repository.sender_confirmation(
            tracking_id, confirmed_by_id
        )

    def assign_carrier(self, tracking_id: UUID, carrier_id: UUID):
        return self.movement_repository.assign_carrier(tracking_id, carrier_id)

    def pickup_confirmation(self, tracking_id: UUID):
        return self.movement_repository.pickup_confirmation(tracking_id)

    def delivery_confirmation(self, tracking_id: UUID):
        return self.movement_repository.delivery_confirmation(tracking_id)

    def receiver_confirmation(self, tracking_id: UUID, confirmed_by_id: UUID):
        return self.movement_repository.receiver_confirmation(
            tracking_id, confirmed_by_id
        )

    def get_unique_tracking_ids(self, schema):
        return self.movement_repository.get_unique_tracking_ids(schema)

    def cancel_movement(self, tracking_id: UUID):
        return self.movement_repository.cancel_movement(tracking_id)


class DonationMovementService(MovementService):
    def __init__(self, movement_repository: DonationMovementRepository):
        self.movement_repository = movement_repository
        super().__init__(movement_repository)


class BloodUnitMovementService(MovementService):
    def __init__(self, movement_repository: BloodUnitRepository):
        self.movement_repository = movement_repository
        super().__init__(movement_repository)
