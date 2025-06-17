from uuid import UUID
from fastapi import APIRouter, Depends

from app.core.container import Container
from app.core.dependencies import get_current_user
from app.core.middleware import inject
from app.core.security import JWTBearer
from app.schema.appointment_schema import (
    AppointmentList,
    AppointmentRead,
    AppointmentCreate,
    AppointmentFilter,
    AppointmentUpdate,
)
from app.schema.user_schema import User
from app.services.appointment_service import AppointmentService
from dependency_injector.wiring import Provide

router = APIRouter(
    prefix="/appointments",
    tags=["Appointment"],
    dependencies=[Depends(JWTBearer())],
)


@router.get("/{id}", response_model=AppointmentRead)
@inject
def get_appointment(
    id: UUID,
    service: AppointmentService = Depends(Provide[Container.appointment_service]),
    current_user: User = Depends(get_current_user),
):
    """Get a specific appointment by ID"""
    return service.get_by_id(id)


@router.get("", response_model=AppointmentList)
@inject
def get_all_appointments(
    find_query: AppointmentFilter = Depends(),
    service: AppointmentService = Depends(Provide[Container.appointment_service]),
    current_user: User = Depends(get_current_user),
):
    """Get list of appointments"""
    return service.get_list(find_query)


@router.post("", response_model=AppointmentRead)
@inject
def create_appointment(
    data: AppointmentCreate,
    service: AppointmentService = Depends(Provide[Container.appointment_service]),
    current_user: User = Depends(get_current_user),
):
    """Create a new appointment"""
    print("................")
    print(data.dict())
    print("................")
    return service.add(data)


@router.patch("/{id}", response_model=AppointmentRead)
@inject
def update_appointment(
    id: UUID,
    data: AppointmentUpdate,
    service: AppointmentService = Depends(Provide[Container.appointment_service]),
    current_user: User = Depends(get_current_user),
):
    """Update an existing appointment"""
    return service.patch(id, data)


@router.delete("/{id}")
@inject
def delete_appointment(
    id: UUID,
    service: AppointmentService = Depends(Provide[Container.appointment_service]),
    current_user: User = Depends(get_current_user),
):
    """Delete an appointment"""
    return service.remove_by_id(id)
