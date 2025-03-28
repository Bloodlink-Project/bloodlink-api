from typing import List, Dict, Any
from uuid import UUID
from app.repository.donation_center_repository import DonationCenterRepository
from app.schema.donation_center import (
    DonationCenterCreate, 
    DonationCenterUpdate, 
    DonationCenterRead,
    DonationCenterSearch
)
from sqlalchemy.exc import IntegrityError
from app.core.exceptions import (
    DonationCenterNotFoundError,
    DuplicateDonationCenterError,
    DonationCenterValidationError,
    DuplicatedError
)

class DonationCenterService:
    def __init__(self, donation_center_repository: DonationCenterRepository):
        self.donation_center_repository = donation_center_repository

    def create(self, schema: DonationCenterCreate) -> DonationCenterRead:
        try:
            return self.donation_center_repository.create(schema)
        except DuplicatedError as e:
            if "unique_location" in str(e):
                raise DuplicateDonationCenterError(schema.latitude, schema.longitude)
            raise DonationCenterValidationError("Failed to create donation center: " + str(e))

    def get_by_id(self, id: UUID) -> DonationCenterRead:
        try:
            return self.donation_center_repository.read_by_id(id)
        except Exception as e:
            raise DonationCenterNotFoundError(str(id))

    def get_all(self) -> Dict[str, Any]:
        search_schema = DonationCenterSearch()
        return self.donation_center_repository.read_by_options(search_schema)

    def get_all_centers(self) -> List[DonationCenterRead]:
        result = self.get_all()
        return result["items"]

    def update(self, id: UUID, schema: DonationCenterUpdate) -> DonationCenterRead:
        try:
            return self.donation_center_repository.update(id, schema)
        except IntegrityError as e:
            if "unique_location" in str(e):
                raise DuplicateDonationCenterError(
                    schema.latitude if schema.latitude is not None else "unchanged",
                    schema.longitude if schema.longitude is not None else "unchanged"
                )
            raise DonationCenterValidationError("Failed to update donation center: " + str(e))
        except Exception as e:
            raise DonationCenterNotFoundError(str(id))

    def delete(self, id: UUID) -> None:
        try:
            self.donation_center_repository.delete_by_id(id)
        except Exception as e:
            raise DonationCenterNotFoundError(str(id)) 