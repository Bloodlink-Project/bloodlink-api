from typing import Optional
from uuid import UUID
from fastapi import HTTPException, UploadFile
from cloudinary.uploader import upload

from app.core.security import get_password_hash
from app.repository.hospital_repository import HospitalRepository
from app.repository.blood_request_repository import (
    BloodRequestItemRepository,
    BloodRequestRepository,
)
from app.services.base_service import BaseService
from app.schema.hospital_schema import HospitalProfileUpdate
from app.model.blood_request import BloodRequestGroup, BloodRequestItem
from app.schema.blood_request_schema import FindBloodRequest

class HospitalService(BaseService):
    def __init__(
        self,
        hospital_repository: HospitalRepository,
        blood_request_repository: BloodRequestRepository,
        blood_request_item_repository: BloodRequestItemRepository,
    ):
        self.hospital_repository = hospital_repository
        self.blood_request_repository = blood_request_repository
        self.blood_request_item_repository = blood_request_item_repository

        # Use hospital repository as default for base service methods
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
            try:
                upload_result = upload(license_document.file)
                file_location = upload_result["secure_url"]
            except Exception as e:
                raise HTTPException(
                    status_code=500, detail=f"Failed to upload license document: {str(e)}"
            )


            hospital.license_document = file_location

        updated_hospital = self.hospital_repository.update(id, hospital)
        return updated_hospital

    # Override base service methods to use blood_request_repository for blood request operations
    def get_list(self, schema):
        """Override to use blood request repository for blood request schemas"""
        if isinstance(schema, FindBloodRequest):
            # Add date range filtering if provided
            filter_dict = schema.dict(exclude_none=True)
            if schema.from_date:
                filter_dict["request_date__gte"] = schema.from_date
                del filter_dict["from_date"]
            if schema.to_date:
                filter_dict["request_date__lte"] = schema.to_date
                del filter_dict["to_date"]

            # Create a new schema with the modified dict
            modified_schema = FindBloodRequest(**filter_dict)
            return self.blood_request_repository.read_by_options(
                modified_schema, eager=True
            )
        return super().get_list(schema)

    def get_by_id(self, id: UUID):
        """Override to use blood request repository for blood request operations"""
        return self.blood_request_repository.read_by_id(id, eager=True)

    def add(self, schema):
        if hasattr(schema, "items"):
            # Create the parent record (BloodRequestGroup) first
            blood_request_group = BloodRequestGroup(
                hospital_id=schema.hospital_id,
                notes=schema.notes,
                status=schema.status.value,  # Use `.value` to get 'pending'
                request_date=schema.request_date,
            )

            # Save the parent record to the database to generate an `id`
            blood_request_group = self.blood_request_repository.create(
                blood_request_group
            )

            # Now create the child records (BloodRequestItem) with the parent's `id`
            items = [
                BloodRequestItem(
                    group_id=blood_request_group.id,  # Use the parent's `id`
                    blood_group=item.blood_group.value,
                    quantity=item.quantity,
                )
                for item in schema.items
            ]

            for item in items:
                self.blood_request_item_repository.create(item)

            blood_request_group.items = items
            return blood_request_group

    def patch(self, id: UUID, schema):
        """Override to use blood request repository for blood request schemas"""
        try:
            return self.blood_request_repository.update(id, schema)
        except:
            return super().patch(id, schema)

    def patch_attr(self, id: UUID, attr: str, value):
        """Override to use blood request repository for blood request operations"""
        try:
            print('value====================', value)
            return self.blood_request_repository.update_attr(id, attr, value)
        except:
            return super().patch_attr(id, attr, value)
