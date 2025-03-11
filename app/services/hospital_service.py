from typing import Optional
from uuid import UUID
from fastapi import UploadFile
from app.core.security import get_password_hash
from app.repository.hospital_repository import HospitalRepository
from app.services.base_service import BaseService
from app.schema.hospital_schema import HospitalProfileUpdate


class HospitalService(BaseService):
    def __init__(self, hospital_repository: HospitalRepository):
        self.hospital_repository = hospital_repository
        super().__init__(hospital_repository)

    def update_hospital_profile(
        self,
        id: UUID,
        profile_update: HospitalProfileUpdate,
        license_document: Optional[UploadFile] = None,
    ):

        hospital = self.hospital_repository.read_by_id(id)
    
        # Update password if provided
        if profile_update.password:
            hospital.password = get_password_hash(profile_update.password)

        # Update location if provided
        if profile_update.location:
            hospital.location = profile_update.location

        # Handle license document upload if provided
        if license_document:
            # Save the file and update the path
            file_location = (
                f"uploads/licenses/{id}_{license_document.filename}"
            )
            with open(file_location, "wb+") as file_object:
                file_content =  license_document.file.read()
                file_object.write(file_content)
            hospital.license_document = file_location
 
        updated_hospital =  self.hospital_repository.update(id, hospital)
        return updated_hospital 
  

