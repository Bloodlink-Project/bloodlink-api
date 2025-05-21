from app.repository.donation_repository import DonationRepository
from app.services.base_service import BaseService


class DonationService(BaseService):
    def __init__(self, donation_repository: DonationRepository):
        self.donation_repository = donation_repository
        super().__init__(donation_repository)
