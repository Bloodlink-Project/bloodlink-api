from typing import Optional
from uuid import UUID
from dependency_injector.wiring import Provide
from fastapi import APIRouter, Depends, Form, UploadFile, File, HTTPException
from datetime import datetime

from app.core.container import Container
from app.core.dependencies import get_current_hospital
from app.core.middleware import inject
from app.core.security import JWTBearer
from app.schema.hospital_schema import Hospital, HospitalProfileUpdate
from app.schema.blood_request_schema import (
    BloodRequestGroup,
    FindBloodRequest,
    FindBloodRequestResult,
    BloodRequestGroupBase,
    BloodRequestCreate,
)
from app.services.hospital_service import HospitalService
from app.model.enums import BloodRequestStatus

router = APIRouter(
    prefix="/hospital", tags=["hospital"], dependencies=[Depends(JWTBearer())]
)


@router.patch("/profile/{id}", response_model=Hospital)
@inject
def update_hospital_profile(
    id: UUID,
    password: Optional[str] = Form(None),
    location: Optional[str] = Form(None),
    license_document: Optional[UploadFile] = File(None),
    service: HospitalService = Depends(Provide[Container.hospital_service]),
    current_user: Hospital = Depends(get_current_hospital),
):
    profile_update = HospitalProfileUpdate(password=password, location=location)
    if current_user.id != id:
        raise HTTPException(
            status_code=403, detail="You can only update your own profile"
        )

    updated_hospital = service.update_hospital_profile(
        id=id,
        profile_update=profile_update,
        license_document=license_document,
    )
    return updated_hospital


@router.post("/blood-request", response_model=BloodRequestGroup)
@inject
def create_blood_request(
    request: BloodRequestCreate,
    service: HospitalService = Depends(Provide[Container.hospital_service]),
    current_hospital: Hospital = Depends(get_current_hospital),
):
    """Create a new blood request with multiple blood types and quantities"""
    print("current_hospital", current_hospital)
    request_data = BloodRequestGroupBase(
        hospital_id=current_hospital.id,
        notes=request.notes,
        items=request.items,
    )
    return service.add(request_data)


@router.get("/blood-requests", response_model=FindBloodRequestResult)
@inject
def get_hospital_blood_requests(
    find_query: FindBloodRequest = Depends(),
    service: HospitalService = Depends(Provide[Container.hospital_service]),
    current_hospital: Hospital = Depends(get_current_hospital),
):
    """Get all blood requests for the current hospital"""
    find_query.hospital_id = current_hospital.id
    return service.get_list(find_query)


@router.get("/blood-request/{request_id}", response_model=BloodRequestGroup)
@inject
def get_blood_request(
    request_id: UUID,
    service: HospitalService = Depends(Provide[Container.hospital_service]),
    current_hospital: Hospital = Depends(get_current_hospital),
):
    """Get a specific blood request by ID"""
    request = service.get_by_id(request_id)
    if request.hospital_id != current_hospital.id:
        raise HTTPException(
            status_code=403, detail="You can only view your own blood requests"
        )
    return request


@router.patch("/blood-request/{id}/cancel", response_model=BloodRequestGroup)
@inject
def cancel_blood_request(
    id: UUID,
    service: HospitalService = Depends(Provide[Container.hospital_service]),
    current_hospital: Hospital = Depends(get_current_hospital),
):
    """Cancel a blood request"""
    request = service.get_by_id(id)
    print("hereeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee")
    print("request",
          request)
    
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
