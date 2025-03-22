from fastapi import APIRouter

from app.api.v1.endpoints.auth import (
    router as auth_router,
)
from app.api.v1.endpoints.hospital import router as hospital_router
from app.api.v1.endpoints.role import router as role_router

# from app.api.v1.endpoints.user import router as user_router
# from app.api.v1.endpoints.hospital_auth_route import router as hospital_auth_router

routers = APIRouter()
router_list = [
    auth_router,
    # user_router,
    # hospital_auth_router,
    hospital_router,
    role_router,
]

for router in router_list:
    # router.tags = routers.tags.append("v1")
    routers.include_router(router)
