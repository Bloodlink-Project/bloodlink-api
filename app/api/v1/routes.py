from fastapi import APIRouter

from app.api.v1.endpoints.auth import router as auth_router, bloodbank_staff_router
from app.api.v1.endpoints.region import router as region_router
from app.api.v1.endpoints.blood_request import router as blood_request_router
from app.api.v1.endpoints.blood_test import blood_test_router, blood_test_type_router
from app.api.v1.endpoints.role import router as role_router
from app.api.v1.endpoints.hospital import router as hospital_router
from app.api.v1.endpoints.hospital_staff import router as hospital_staff_router
from app.api.v1.endpoints.user import router as user_router
from app.api.v1.endpoints.collection_center import (
    public_router as collection_center_public_router,
    router as collection_center_router,
)
from app.api.v1.endpoints.blood_unit import router as blood_unit_router
from app.api.v1.endpoints.donation import router as donation_router
from app.api.v1.endpoints.patient import router as patient_router
from app.api.v1.endpoints.transfusion import router as transfusion_router
from app.api.v1.endpoints.fhir import router as fhir_router
from app.api.v1.endpoints.donation_movement import router as donation_movement_router
from app.api.v1.endpoints.form import router as form_router
from app.api.v1.endpoints.appointment import router as appointment_router
from app.api.v1.endpoints.campaign import router as campaign_router
from app.api.v1.endpoints.blood_unit_movement import (
    router as blood_unit_movement_router,
)
from app.api.v1.endpoints.blood_demand_prediction import (
    router as blood_demand_prediction_router,
)

routers = APIRouter()
router_list = [
    auth_router,
    fhir_router,
    role_router,
    hospital_router,
    hospital_staff_router,
    bloodbank_staff_router,
    region_router,
    blood_request_router,
    blood_test_type_router,
    blood_test_router,
    blood_unit_router,
    user_router,
    collection_center_public_router,
    collection_center_router,
    donation_router,
    patient_router,
    transfusion_router,
    donation_movement_router,
    form_router,
    appointment_router,
    campaign_router,
    blood_unit_movement_router,
    blood_demand_prediction_router,
]

for router in router_list:
    # router.tags = routers.tags.append("v1")
    routers.include_router(router)
