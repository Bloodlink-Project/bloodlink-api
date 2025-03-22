from dependency_injector import containers, providers

from app.core.config import configs
from app.core.database import Database
from app.repository import *
from app.repository.blood_request_repository import BloodRequestItemRepository
from app.repository.role_repository import BloodbankRoleRepository
from app.services import *
from app.services.role_service import RoleService


class Container(containers.DeclarativeContainer):
    wiring_config = containers.WiringConfiguration(
        modules=[
            "app.api.v1.endpoints.auth",
            "app.api.v1.endpoints.user",
            "app.api.v1.endpoints.hospital_auth_route",
            "app.api.v1.endpoints.hospital",
            "app.api.v1.endpoints.role",
            "app.core.dependencies",
        ]
    )

    db = providers.Singleton(Database, db_url=configs.DATABASE_URI)

    user_repository = providers.Factory(
        BloodbankUserRepository, session_factory=db.provided.session
    )
    auth_service = providers.Factory(AuthService, user_repository=user_repository)
    user_service = providers.Factory(UserService, user_repository=user_repository)

    hospital_repository = providers.Factory(
        HospitalRepository, session_factory=db.provided.session
    )

    blood_request_repository = providers.Factory(
        BloodRequestRepository, session_factory=db.provided.session
    )
    blood_request_item_repository = providers.Factory(
        BloodRequestItemRepository, session_factory=db.provided.session
    )

    hospital_auth_service = providers.Factory(
        HospitalAuthService,
        hospital_repository=hospital_repository,
    )
    hospital_service = providers.Factory(
        HospitalService,
        hospital_repository=hospital_repository,
        blood_request_repository=blood_request_repository,
        blood_request_item_repository=blood_request_item_repository,
    )

    role_repository = providers.Factory(
        BloodbankRoleRepository, session_factory=db.provided.session
    )
    role_service = providers.Factory(RoleService, role_repository=role_repository)
