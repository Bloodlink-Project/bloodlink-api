from uuid import UUID
from fastapi import APIRouter, Depends
from dependency_injector.wiring import Provide
from app.core.container import Container
from app.core.middleware import inject
from app.core.dependencies import get_current_user
from app.schema.movement_schema import (
    AssignCarrier,
    DonationMovementCreate,
    DonationMovement,
    FindDonationMovementResult,
    FindDonationMovement,
)
from app.schema.user_schema import User
from app.core.security import JWTBearer
from app.services.movement_service import DonationMovementService

router = APIRouter(
    prefix="/donation-movements",
    tags=["Donation Movements"],
    dependencies=[Depends(JWTBearer())],
)


@router.post("", response_model=DonationMovement)
@inject
def create(
    schema: DonationMovementCreate,
    service: DonationMovementService = Depends(
        Provide[Container.donation_movement_service]
    ),
    current_user: User = Depends(get_current_user),
) -> DonationMovement:
    return service.add(schema)


@router.get("/{id}", response_model=DonationMovement)
@inject
def get_donation(
    id: UUID,
    service: DonationMovementService = Depends(
        Provide[Container.donation_movement_service]
    ),
    current_user: User = Depends(get_current_user),
) -> DonationMovement:
    return service.get_by_id(id)


@router.get(
    "/tracking/unique-ids",
    response_model=FindDonationMovementResult,
)
@inject
def get_unique_tracking_ids(
    search_params: FindDonationMovement = Depends(),
    service: DonationMovementService = Depends(
        Provide[Container.donation_movement_service]
    ),
    current_user: User = Depends(get_current_user),
):
    return service.get_unique_tracking_ids(search_params)


@router.get("", response_model=FindDonationMovementResult)
@inject
def get_all_donations(
    search_params: FindDonationMovement = Depends(),
    service: DonationMovementService = Depends(
        Provide[Container.donation_movement_service]
    ),
    current_user: User = Depends(get_current_user),
) -> FindDonationMovementResult:
    return service.get_list(search_params)


@router.post("/assign-carrier/{tracking_id}")
@inject
def assign_carrier(
    tracking_id: UUID,
    schema: AssignCarrier,
    service: DonationMovementService = Depends(
        Provide[Container.donation_movement_service]
    ),
    current_user: User = Depends(get_current_user),
):
    service.assign_carrier(tracking_id, schema.carrier_id)


@router.post("/sender-confirmation/{tracking_id}")
@inject
def sender_confirmation(
    tracking_id: UUID,
    service: DonationMovementService = Depends(
        Provide[Container.donation_movement_service]
    ),
    current_user: User = Depends(get_current_user),
):
    service.sender_confirmation(tracking_id, current_user.id)


@router.post("/pickup-confirmation/{tracking_id}")
@inject
def pickup_confirmation(
    tracking_id: UUID,
    service: DonationMovementService = Depends(
        Provide[Container.donation_movement_service]
    ),
    current_user: User = Depends(get_current_user),
):
    service.pickup_confirmation(tracking_id)


@router.post("/delivery-confirmation/{tracking_id}")
@inject
def delivery_confirmation(
    tracking_id: UUID,
    service: DonationMovementService = Depends(
        Provide[Container.donation_movement_service]
    ),
    current_user: User = Depends(get_current_user),
):
    service.delivery_confirmation(tracking_id)


@router.post("/receiver-confirmation/{tracking_id}")
@inject
def receiver_confirmation(
    tracking_id: UUID,
    service: DonationMovementService = Depends(
        Provide[Container.donation_movement_service]
    ),
    current_user: User = Depends(get_current_user),
):
    service.receiver_confirmation(tracking_id, current_user.id)


@router.post("/cancel/{tracking_id}")
@inject
def cancel_donation(
    tracking_id: UUID,
    service: DonationMovementService = Depends(
        Provide[Container.donation_movement_service]
    ),
    current_user: User = Depends(get_current_user),
):
    service.cancel_movement(tracking_id)
