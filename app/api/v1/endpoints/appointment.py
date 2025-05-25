from fastapi import APIRouter, Depends

from app.core.container import Container
from app.core.middleware import inject
from app.core.security import JWTBearer
from app.schema.appointment_schema import AppointmentList, AppointmentRead, AppointmentCreate, AppointmentFilter, AppointmentUpdate
from app.services.appointment_service import AppointmentService
from dependency_injector.wiring import Provide

router = APIRouter(
    prefix="/appointment",
    tags=["Appointment"],
    # dependencies=[Depends(JWTBearer())],
)

@router.get("/get_appointment/{id}", response_model=AppointmentRead)
@inject
def get_appointment(
    id: str,
    service: AppointmentService = Depends(Provide[Container.appointment_service]),
):
    """Get a specific appointment by ID"""
    return service.get_by_id(id)

@router.get("/get_all_appointments", response_model=AppointmentList)
@inject
def get_all_appointments(
    find_query: AppointmentFilter = Depends(),
    service: AppointmentService = Depends(Provide[Container.appointment_service]),
):
    """Get list of appointments"""
    return service.get_list(find_query)

@router.post("/create_appointment", response_model=AppointmentRead)
@inject
def create_appointment(
    data: AppointmentCreate,
    service: AppointmentService = Depends(Provide[Container.appointment_service]),
):
    """Create a new appointment"""
    return service.add(data)

@router.patch("/update_appointment/{id}", response_model=AppointmentRead)
@inject
def update_appointment(
    id: str,
    data: AppointmentUpdate,
    service: AppointmentService = Depends(Provide[Container.appointment_service]),
):
    """Update an existing appointment"""
    return service.patch(id, data)

@router.delete("/delete_appointment/{id}")
@inject
def delete_appointment(
    id: str,
    service: AppointmentService = Depends(Provide[Container.appointment_service]),
):
    """Delete an appointment"""
    return service.remove_by_id(id)