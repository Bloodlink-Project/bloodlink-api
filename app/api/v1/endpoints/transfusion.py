from uuid import UUID

from dependency_injector.wiring import Provide
from fastapi import APIRouter, Depends

from app.core.container import Container
from app.core.dependencies import get_current_user
from app.core.middleware import inject
from app.core.security import JWTBearer
from app.schema.transfusion_schema import (
    FindTransfusion,
    FindTransfusionResult,
    TransfusionCreate,
    TransfusionRead,
    TransfusionUpdate,
)
from app.schema.user_schema import User
from app.services.transfusion_service import TransfusionService

router = APIRouter(
    prefix="/transfusions",
    tags=["Transfusion"],
    dependencies=[Depends(JWTBearer())],
)


@router.get("", response_model=FindTransfusionResult)
@inject
def get_transfusions(
    find_query: FindTransfusion = Depends(),
    service: TransfusionService = Depends(Provide[Container.transfusion_service]),
    current_user: User = Depends(get_current_user),
):
    """Get list of transfusions"""
    return service.get_list(find_query)


@router.get("/donors/{id}", response_model=FindTransfusionResult)
@inject
def get_donor_transfusions(
    id: UUID,
    service: TransfusionService = Depends(Provide[Container.transfusion_service]),
    current_user: User = Depends(get_current_user),
):
    """Get list of transfusions for donors donations"""
    return service.get_transfusions_by_donor_id(id)


@router.get("/{id}", response_model=TransfusionRead)
@inject
def get_transfusion(
    id: UUID,
    service: TransfusionService = Depends(Provide[Container.transfusion_service]),
    current_user: User = Depends(get_current_user),
):
    """Get a specific transfusion by ID"""
    return service.get_by_id(id)


@router.post("", response_model=TransfusionRead)
@inject
def create_transfusion(
    transfusion: TransfusionCreate,
    service: TransfusionService = Depends(Provide[Container.transfusion_service]),
    current_user: User = Depends(get_current_user),
):
    """Create a new transfusion"""
    return service.add(transfusion)


@router.patch("/{id}", response_model=TransfusionRead)
@inject
def update_transfusion(
    id: UUID,
    transfusion: TransfusionUpdate,
    service: TransfusionService = Depends(Provide[Container.transfusion_service]),
    current_user: User = Depends(get_current_user),
):
    """Update a transfusion"""
    return service.patch(id, transfusion)


@router.put("/{id}", response_model=TransfusionRead)
@inject
def whole_update_transfusion(
    id: UUID,
    transfusion: TransfusionCreate,
    service: TransfusionService = Depends(Provide[Container.transfusion_service]),
    current_user: User = Depends(get_current_user),
):
    """Update a transfusion"""
    return service.put_update(id, transfusion)


@router.delete("/{id}", status_code=204)
@inject
def delete_transfusion(
    id: UUID,
    service: TransfusionService = Depends(Provide[Container.transfusion_service]),
    current_user: User = Depends(get_current_user),
):
    """Delete a transfusion"""
    service.remove_by_id(id)
    return None
