from uuid import UUID
from dependency_injector.wiring import Provide
from fastapi import APIRouter, Depends, HTTPException

from app.core.container import Container
from app.core.dependencies import get_current_active_user, get_current_hospital
from app.core.middleware import inject
from app.core.security import JWTBearer
from app.schema.hospital_schema import Hospital
from app.schema.blood_request_schema import (
    ApproveBloodRequest,
    BloodRequest,
    BloodRequestItem,
    BloodRequestItemUpdate,
    FindBloodRequest,
    FindBloodRequestResult,
    BloodRequestCreate,
    BloodRequestUpdate,
)
from app.schema.user_schema import User
from app.services.blood_request_service import BloodRequestService, BloodResponseService
from app.model.enums import BloodRequestStatus

router = APIRouter(
    prefix="/blood-requests",
    tags=["Blood Requests"],
    dependencies=[Depends(JWTBearer())],
)


@router.post("", response_model=BloodRequest)
@inject
def create_blood_request(
    request: BloodRequestCreate,
    service: BloodRequestService = Depends(Provide[Container.blood_request_service]),
    current_hospital: Hospital = Depends(get_current_hospital),
):
    """Create a new blood request with multiple blood types and quantities"""

    if request.hospital_id != current_hospital.id:
        raise HTTPException(
            status_code=403,
            detail="You can only create blood requests for your hospital",
        )

    return service.add(request)


@router.post("/{id}/approve", response_model=BloodRequest)
@inject
def approve_blood_request(
    id: UUID,
    response: ApproveBloodRequest,
    request_service: BloodRequestService = Depends(
        Provide[Container.blood_request_service]
    ),
    response_service: BloodResponseService = Depends(
        Provide[Container.blood_response_service]
    ),
    current_user: User = Depends(get_current_active_user),
):
    """Approve request"""

    req = request_service.approve_request(id)
    response_service.add(response)
    return req


@router.get("", response_model=FindBloodRequestResult)
@inject
def get_blood_requests(
    find_query: FindBloodRequest = Depends(),
    service: BloodRequestService = Depends(Provide[Container.blood_request_service]),
    current_user: User = Depends(get_current_active_user),
):
    """Get blood requests"""
    # if current_user.hospital:
    #     find_query.hospital_id__eq = current_user.hospital.id
    return service.get_list(find_query)


@router.get("/{request_id}", response_model=BloodRequest)
@inject
def get_blood_request(
    request_id: UUID,
    service: BloodRequestService = Depends(Provide[Container.blood_request_service]),
    current_user: User = Depends(get_current_active_user),
):
    """Get a specific blood request by ID"""
    request = service.get_by_id(request_id)
    # if current_user.hospital and request.hospital_id != current_user.hospital.id:
    #     raise HTTPException(
    #         status_code=404,
    #         detail=f"not found id : {request_id}",
    #     )
    return request


@router.patch("/{id}/cancel", response_model=BloodRequest)
@inject
def cancel_blood_request(
    id: UUID,
    service: BloodRequestService = Depends(Provide[Container.blood_request_service]),
    current_hospital: Hospital = Depends(get_current_hospital),
):
    """Cancel a blood request"""
    request = service.get_by_id(id)

    if request.hospital_id != current_hospital.id:
        raise HTTPException(
            status_code=403, detail="You can only cancel your own blood requests"
        )

    if request.status == BloodRequestStatus.CANCELLED:
        raise HTTPException(
            status_code=400,
            detail=f"Request with ID {id} is already cancelled",
        )

    if request.status != BloodRequestStatus.PENDING:
        raise HTTPException(
            status_code=400,
            detail=f"Cannot cancel request with status: {request.status}",
        )

    return service.patch_attr(id, "status", BloodRequestStatus.CANCELLED)


@router.patch("/{request_id}", response_model=BloodRequest)
@inject
def update_blood_request(
    request_id: UUID,
    update_data: BloodRequestUpdate,
    service: BloodRequestService = Depends(Provide[Container.blood_request_service]),
    current_user: User = Depends(get_current_active_user),
):
    """Update a blood request"""

    # if current_user.hospital:
    # request = service.get_by_id(request_id)
    # if request.hospital_id != current_user.hospital.id:
    #     raise HTTPException(
    #         status_code=404,
    #         detail=f"not found id : {request_id}",
    #     )
    #     update_data.status = request.status
    return service.patch(request_id, update_data)


@router.delete("/{request_id}", status_code=204)
@inject
def delete_blood_request(
    request_id: UUID,
    service: BloodRequestService = Depends(Provide[Container.blood_request_service]),
    current_hospital: Hospital = Depends(get_current_hospital),
):
    """Delete a blood request"""
    # request = service.get_by_id(request_id)

    # if request.hospital_id != current_hospital.id:
    #     raise HTTPException(
    #         status_code=404,
    #         detail=f"not found id : {request_id}",
    #     )

    service.remove_by_id(request_id)
    return None


@router.patch("/{request_id}/items/{item_id}", response_model=BloodRequestItem)
@inject
def update_blood_request_item(
    request_id: UUID,
    item_id: UUID,
    update_data: BloodRequestItemUpdate,
    service: BloodRequestService = Depends(
        Provide[Container.blood_request_item_service]
    ),
    current_user: User = Depends(get_current_active_user),
):
    """Update a blood request item"""
    return service.patch(item_id, update_data)


@router.delete("/{request_id}/items/{item_id}")
@inject
def delete_blood_request_item(
    request_id: UUID,
    item_id: UUID,
    service: BloodRequestService = Depends(
        Provide[Container.blood_request_item_service]
    ),
    current_user: User = Depends(get_current_active_user),
):
    """Update a blood request item"""
    return service.remove_by_id(item_id)
