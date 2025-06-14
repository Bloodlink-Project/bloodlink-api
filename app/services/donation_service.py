from app.repository.donation_repository import DonationRepository
from app.services.base_service import BaseService
from app.schema.donation import DonationCreate, DonationBase
from app.model.user import DonorUser
from datetime import datetime, timedelta


class DonationService(BaseService):
    def __init__(self, donation_repository: DonationRepository):
        self.donation_repository = donation_repository
        super().__init__(donation_repository)

    def update_donation_streak(self, donor: DonorUser, donation_date: datetime):
        if donor.last_donation_date:
            diff = donation_date - donor.last_donation_date
            if timedelta(days=85) <= diff <= timedelta(days=95):
                donor.streak += 1
            else:
                donor.streak = 0
        else:
            donor.streak = 1

        donor.max_streak = max(donor.max_streak, donor.streak)
        donor.last_donation_date = donation_date

    def add(self, schema: DonationCreate) -> DonationBase:
        donation = self.donation_repository.create(schema)

        donor: DonorUser = self.donor_repository.get(schema.donor_id)
        self.update_donation_streak(donor, schema.donation_date)

        self.donor_repository.update(donor.id, donor)

        return donation