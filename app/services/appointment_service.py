from app.repository.appointment_repository import AppointmentRepository
from app.services.base_service import BaseService


class AppointmentService(BaseService):
    def __init__(self, appointment_repository: AppointmentRepository):
        self.appointment_repository = appointment_repository
        super().__init__(appointment_repository)
