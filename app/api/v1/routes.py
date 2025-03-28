from fastapi import APIRouter

from app.api.v1.endpoints.auth import (
    router as auth_router,
)
from app.api.v1.endpoints.blood_request import router as blood_request_router
from app.api.v1.endpoints.blood_test import router as blood_test_router
from app.api.v1.endpoints.role import router as role_router
from app.api.v1.endpoints.hospital import router as hospital_router
from app.api.v1.endpoints.hospital_staff import router as hospital_staff_router
from app.api.v1.endpoints.user import router as user_router
from app.api.v1.endpoints.donation_center import router as donation_center_router


routers = APIRouter()
router_list = [
    auth_router,
    role_router,
    hospital_router,
    hospital_staff_router,
    blood_request_router,
    blood_test_router,
    user_router,
    donation_center_router,
]

for router in router_list:
    # router.tags = routers.tags.append("v1")
    routers.include_router(router)
