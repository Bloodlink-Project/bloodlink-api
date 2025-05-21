from uuid import UUID

from dependency_injector.wiring import Provide
from fastapi import APIRouter, Depends

from app.core.container import Container
from app.core.dependencies import get_current_user
from app.core.middleware import inject
from app.core.security import JWTBearer
from app.schema.region_schema import (
    FindRegion,
    FindRegionResult,
    Region,
    RegionCreate,
    RegionUpdate,
)
from app.schema.user_schema import User
from app.services.region_service import RegionService


router = APIRouter(
    prefix="/regions",
    tags=["Regions"],
    dependencies=[Depends(JWTBearer())],
)


@router.get("", response_model=FindRegionResult)
@inject
def get_regions(
    find_query: FindRegion = Depends(),
    service: RegionService = Depends(Provide[Container.region_service]),
    current_user: User = Depends(get_current_user),
):
    """Get list of regions"""
    return service.get_list(find_query)


@router.get("/{id}", response_model=Region)
@inject
def get_region(
    id: UUID,
    service: RegionService = Depends(Provide[Container.region_service]),
    current_user: User = Depends(get_current_user),
):
    """Get a specific region by ID"""
    return service.get_by_id(id)


@router.post("", response_model=Region)
@inject
def create_region(
    region: RegionCreate,
    service: RegionService = Depends(Provide[Container.region_service]),
    current_user: User = Depends(get_current_user),
):
    """Create a new region"""
    return service.add(region)


@router.patch("/{id}", response_model=Region)
@inject
def update_region(
    id: UUID,
    region: RegionUpdate,
    service: RegionService = Depends(Provide[Container.region_service]),
    current_user: User = Depends(get_current_user),
):
    """Update a region"""
    return service.patch(id, region)


@router.put("/{id}", response_model=Region)
@inject
def whole_update_region(
    id: UUID,
    region: RegionCreate,
    service: RegionService = Depends(Provide[Container.region_service]),
    current_user: User = Depends(get_current_user),
):
    """Update a region"""
    return service.put_update(id, region)


@router.delete("/{id}", status_code=204)
@inject
def delete_region(
    id: UUID,
    service: RegionService = Depends(Provide[Container.region_service]),
    current_user: User = Depends(get_current_user),
):
    """Delete a region"""
    service.remove_by_id(id)
    return None
