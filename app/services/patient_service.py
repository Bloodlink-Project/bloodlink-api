from app.services.base_service import BaseService


class PatientService(BaseService):
    def __init__(self, patient_repository):
        self.patient_repository = patient_repository
        super().__init__(patient_repository)
