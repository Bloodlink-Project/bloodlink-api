from uuid import UUID

from dependency_injector.wiring import Provide
from fastapi import APIRouter, Depends

from app.core.container import Container
from app.core.dependencies import get_current_super_user
from app.core.middleware import inject
from app.core.security import JWTBearer
from app.schema.collection_center import (
    CollectionCenterCreate,
    CollectionCenterUpdate,
    CollectionCenterRead,
    FindCollectionCenter,
    FindCollectionCenterResult,
)
from app.schema.user_schema import User
from app.services.collection_center_service import CollectionCenterService

public_router = APIRouter(
    prefix="/donation-centers",
    tags=["Donation Centers"],
)

router = APIRouter(
    prefix="/donation-centers",
    tags=["Donation Centers"],
    dependencies=[Depends(JWTBearer())],
)


@public_router.get("/{id}", response_model=CollectionCenterRead)
@inject
def get_donation_center(
    id: UUID,
    service: CollectionCenterService = Depends(
        Provide[Container.collection_center_service]
    ),
) -> CollectionCenterRead:
    """Get a specific donation center by ID"""
    return service.get_by_id(id)


@public_router.get("", response_model=FindCollectionCenterResult)
@inject
def get_all_donation_centers(
    find_query: FindCollectionCenter = Depends(),
    service: CollectionCenterService = Depends(
        Provide[Container.collection_center_service]
    ),
):
    """Get list of colleciton centers"""
    return service.get_list(find_query)


@router.post("", response_model=CollectionCenterRead)
@inject
def create_donation_center(
    schema: CollectionCenterCreate,
    service: CollectionCenterService = Depends(
        Provide[Container.collection_center_service]
    ),
    current_user: User = Depends(get_current_super_user),
) -> CollectionCenterRead:
    return service.add(schema)


@router.patch("/{id}", response_model=CollectionCenterRead)
@inject
def update_donation_center(
    id: UUID,
    schema: CollectionCenterUpdate,
    service: CollectionCenterService = Depends(
        Provide[Container.collection_center_service]
    ),
    current_user: User = Depends(get_current_super_user),
) -> CollectionCenterRead:
    return service.patch(id, schema)


@router.delete("/{id}")
@inject
def delete_donation_center(
    id: UUID,
    service: CollectionCenterService = Depends(
        Provide[Container.collection_center_service]
    ),
    current_user: User = Depends(get_current_super_user),
):
    """Delete a donation center"""
    service.remove_by_id(id)
