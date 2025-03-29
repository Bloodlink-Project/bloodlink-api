from uuid import UUID
from app.model.user import HospitalUser
from app.repository.hospital_repository import HospitalRepository
from app.repository.user_repository import HospitalUserRepository
from app.schema.hospital_schema import FindHospitalStaff
from app.services.base_service import BaseService
from app.util.email import send_registration_email
from app.core.config import configs


class HospitalService(BaseService):
    def __init__(
        self,
        hospital_repository: HospitalRepository,
        hospital_user_repository: HospitalUserRepository,
    ):
        self.hospital_repository = hospital_repository
        self.hospital_user_repository = hospital_user_repository
        super().__init__(hospital_repository)

    def get_contact_person(self, hospital_id: UUID) -> HospitalUser:
        contact_persons = self.hospital_user_repository.read_by_options(
            FindHospitalStaff(hospital_id__eq=hospital_id, is_contact_person=True)
        )

        if contact_persons:
            return contact_persons.get("items", [None])[0]
        return None

    def get_staff_by_id(self, staff_id: UUID) -> HospitalUser:
        return self.hospital_user_repository.read_by_id(staff_id)

    def add_staff(self, hospital_id: UUID, staff: HospitalUser) -> HospitalUser:
        user = self.hospital_repository.add_staff(hospital_id, staff)
        try:
            send_registration_email(
                staff.email,
                f"{configs.CLIENT_URL}/auth/verify?token={user.user_token}&type=hospital",
            )
        except Exception as e:
            print(f"Error sending email: {e}")

        return user

    def remove_staff(self, staff_id: UUID) -> None:
        return self.hospital_user_repository.delete_by_id(staff_id)

    def activate_staff(self, hospital_id: UUID, staff_id: UUID) -> None:
        return self.hospital_user_repository.update(staff_id, {"is_active": True})

    def deactivate_staff(self, hospital_id: UUID, staff_id: UUID) -> None:
        return self.hospital_user_repository.update(staff_id, {"is_active": False})

    def get_staff(self, hospital_id: UUID) -> HospitalUser:
        return self.hospital_user_repository.read_by_options(
            FindHospitalStaff(hospital_id__eq=hospital_id)
        )
