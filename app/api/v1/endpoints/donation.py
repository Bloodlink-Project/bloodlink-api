from typing import List
from uuid import UUID
from fastapi import APIRouter, Depends
from dependency_injector.wiring import Provide
from app.core.container import Container
from app.core.middleware import inject
from app.core.dependencies import get_current_super_user
from app.schema.donation import (
    DonationCreate,
    DonationUpdate,
    DonationRead,
    FindDonation,
    FindDonationResult,
)
from app.schema.user_schema import User
from app.services.donation_service import DonationService
from app.core.security import JWTBearer

router = APIRouter(
    prefix="/donations",
    tags=["Donations"],
    dependencies=[Depends(JWTBearer())],
)


@router.post("", response_model=DonationRead)
@inject
def create_donation(
    schema: DonationCreate,
    service: DonationService = Depends(Provide[Container.donation_service]),
    current_user: User = Depends(get_current_super_user),
) -> DonationRead:
    return service.add(schema)


@router.get("/{id}", response_model=DonationRead)
@inject
def get_donation(
    id: UUID,
    service: DonationService = Depends(Provide[Container.donation_service]),
    current_user: User = Depends(get_current_super_user),
) -> DonationRead:
    return service.get_by_id(id)


@router.get("", response_model=FindDonationResult)
@inject
def get_all_donations(
    search_params: FindDonation = Depends(),
    service: DonationService = Depends(Provide[Container.donation_service]),
    current_user: User = Depends(get_current_super_user),
) -> FindDonationResult:
    return service.get_list(search_params)


@router.patch("/{id}", response_model=DonationRead)
@inject
def update_donation(
    id: UUID,
    schema: DonationUpdate,
    service: DonationService = Depends(Provide[Container.donation_service]),
    current_user: User = Depends(get_current_super_user),
) -> DonationRead:
    return service.patch(id, schema)


@router.put("/{id}", response_model=DonationRead)
@inject
def whole_update_blood_unit(
    id: UUID,
    schema: DonationUpdate,
    service: DonationService = Depends(Provide[Container.donation_service]),
    current_user: User = Depends(get_current_super_user),
) -> DonationRead:
    return service.put_update(id, schema)


@router.delete("/{id}")
@inject
def delete_donation(
    id: UUID,
    service: DonationService = Depends(Provide[Container.donation_service]),
    current_user: User = Depends(get_current_super_user),
) -> None:
    service.remove_by_id(id)
