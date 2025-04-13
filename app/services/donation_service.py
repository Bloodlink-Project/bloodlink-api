from typing import List, Dict, Any
from uuid import UUID
from sqlalchemy.exc import IntegrityError
from app.repository.donation_repository import DonationRepository
from app.schema.donation import DonationCreate, DonationUpdate, DonationRead
from app.services.base_service import BaseService

class DonationService(BaseService):
    def __init__(self, donation_repository: DonationRepository):
        self.donation_repository = donation_repository
        super().__init__(donation_repository)