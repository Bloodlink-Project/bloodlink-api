
from uuid import UUID
from fastapi import APIRouter, Depends

from app.core.security import JWTBearer
from app.core.middleware import inject
from app.core.container import Container
from app.core.dependencies import get_current_user
from dependency_injector.wiring import Provide


from app.services.campaign_service import CampaignService

from app.schema.user_schema import User
from app.schema.campaign_schema import (
    CampaignCreate,
    CampaignFindResult,
    CampaignRead,
    CampaignUpdate,
)


router = APIRouter(
    prefix="/campaigns",
    tags=["Campaigns"],
    dependencies=[Depends(JWTBearer())],
)


@router.get("/{id}", response_model=CampaignRead)
@inject
def get_campaign(
    id: UUID,
    service: CampaignService = Depends(Provide[Container.campaign_service]),
    current_user: User = Depends(get_current_user),
):
    """Get a specific campaign by ID"""
    return service.get_by_id(id)

from app.schema.campaign_schema import CampaignFind  # ensure this is imported


@router.get("/", response_model=CampaignFindResult)
@inject
def get_all_campaigns(
    find_query: CampaignFind = Depends(),
    service: CampaignService = Depends(Provide[Container.campaign_service]),
    current_user: User = Depends(get_current_user),
):
    """Get list of campaigns"""
    return service.get_list(find_query)

@router.post("", response_model=CampaignRead)
@inject
def create_campaign(
    schema: CampaignCreate,
    service: CampaignService = Depends(Provide[Container.campaign_service]),
) -> CampaignRead:
    """Create a new campaign"""
    return service.add(schema)

@router.patch("/{id}", response_model=CampaignRead)
@inject
def update_campaign(
    id: str,
    schema: CampaignUpdate,
    service: CampaignService = Depends(Provide[Container.campaign_service]),
) -> CampaignRead:
    """Update an existing campaign"""
    return service.patch(id, schema)

@router.delete("/{id}")
@inject
def delete_campaign(
    id: UUID,
    service: CampaignService = Depends(Provide[Container.campaign_service]),
):
    """Delete a campaign by ID"""
    return service.remove_by_id(id)

