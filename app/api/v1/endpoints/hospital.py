from typing import Optional
from uuid import UUID
from dependency_injector.wiring import Provide
from fastapi import APIRouter, Depends, Form, UploadFile, File, HTTPException

from app.core.container import Container
from app.core.dependencies import get_current_hospital
from app.core.middleware import inject
from app.core.security import JWTBearer
from app.schema.hospital_schema import Hospital, HospitalProfileUpdate
from app.services.hospital_service import HospitalService

router = APIRouter(prefix="/hospital", tags=["hospital"], dependencies=[Depends(JWTBearer())])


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
    print("id", id)
    print("password", password)
    print("location", location)
    print("license_document", license_document)

    profile_update = HospitalProfileUpdate(password=password, location=location)
    if current_user.id != id:
        raise HTTPException(status_code=403, detail="You can only update your own profile")
    
    updated_hospital =  service.update_hospital_profile(
        id=id,
        profile_update=profile_update,
        license_document=license_document,
    )

    print(updated_hospital)
    return updated_hospital

