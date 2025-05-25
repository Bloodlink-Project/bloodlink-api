from app.model.appointment import Appointment
from app.model.collection_center import CollectionCenter
from app.repository.appointment_repository import AppointmentRepository
from app.schema.appointment_schema import AppointmentCreate
from app.schema.user_schema import Donor
from app.services.base_service import BaseService
from sqlalchemy.orm import joinedload


class AppointmentService(BaseService):
    def __init__(
        self,
        appointment_repository: AppointmentRepository,
    ):
        self.appointment_repository = appointment_repository
        super().__init__(appointment_repository)