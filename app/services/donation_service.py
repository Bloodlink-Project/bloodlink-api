from fastapi import HTTPException
from app.repository.donation_repository import DonationRepository
from app.repository.user_repository import DonorUserRepository
from app.services.base_service import BaseService
from app.schema.donation import DonationCreate, DonationBase
from app.model.user import DonorUser
from datetime import datetime, timedelta


class DonationService(BaseService):
    def __init__(self, donation_repository: DonationRepository, donor_user_repository: DonorUserRepository):
        self.donation_repository = donation_repository
        self.donor_user_repository = donor_user_repository
        super().__init__(donation_repository)

    def update_donation_streak(self, donor: DonorUser, donation_date: datetime):
        if donor.last_donation_date:
            #  convert to offset-naive datetime for comparison
            donation_date = donation_date.replace(tzinfo=None)
            diff = donation_date - donor.last_donation_date


            if timedelta(days=85) <= diff <= timedelta(days=95):
                donor.streak += 1

            elif diff > timedelta(days=95):
                donor.streak = 1

            elif diff < timedelta(days=85):
                raise HTTPException  (
                    status_code=400,
                    detail=f"You can not donate again within 85 days of your last donation."
                )
        else:
            donor.streak = 1

        donor.max_streak = max(donor.max_streak, donor.streak)
        donor.last_donation_date = donation_date

    def add(self, schema: DonationCreate) -> DonationBase:
        donation = self.donation_repository.create(schema)

        donor: DonorUser = self.donor_user_repository.read_by_id(schema.donor_id)
        self.update_donation_streak(donor, schema.collection_date)

        self.donor_user_repository.update(donor.id, donor)

        return donation