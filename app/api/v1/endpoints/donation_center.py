from typing import List
from uuid import UUID
from fastapi import APIRouter, Depends
from app.core.dependencies import get_donation_center_service
from app.core.security import JWTBearer
from app.schema.donation_center import DonationCenterCreate, DonationCenterUpdate, DonationCenterRead
from app.services.donation_center_service import DonationCenterService

router = APIRouter(prefix="/donation-centers", tags=["donation-centers"], dependencies=[Depends(JWTBearer())])

@router.post("", response_model=DonationCenterRead)
def create_donation_center(
    schema: DonationCenterCreate,
    service: DonationCenterService = Depends(get_donation_center_service)
) -> DonationCenterRead:
    return service.create(schema)

@router.get("/{id}", response_model=DonationCenterRead)
def get_donation_center(
    id: UUID,
    service: DonationCenterService = Depends(get_donation_center_service)
) -> DonationCenterRead:
    return service.get_by_id(id)

@router.get("", response_model=List[DonationCenterRead])
def get_all_donation_centers(
    service: DonationCenterService = Depends(get_donation_center_service)
) -> List[DonationCenterRead]:
    return service.get_all_centers()

@router.put("/{id}", response_model=DonationCenterRead)
def update_donation_center(
    id: UUID,
    schema: DonationCenterUpdate,
    service: DonationCenterService = Depends(get_donation_center_service)
) -> DonationCenterRead:
    return service.update(id, schema)

@router.delete("/{id}")
def delete_donation_center(
    id: UUID,
    service: DonationCenterService = Depends(get_donation_center_service)
) -> None:
    service.delete(id) 