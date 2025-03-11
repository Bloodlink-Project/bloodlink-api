from dependency_injector import containers, providers

from app.core.config import configs
from app.core.database import Database
from app.repository import *
from app.services import *


class Container(containers.DeclarativeContainer):
    wiring_config = containers.WiringConfiguration(
        modules=[
            "app.api.v1.endpoints.auth",
            "app.api.v1.endpoints.user",
            "app.api.v1.endpoints.hospital_auth_route",
            "app.api.v1.endpoints.hospital",
            "app.core.dependencies",
        ]
    )

    db = providers.Singleton(Database, db_url=configs.DATABASE_URI)

    user_repository = providers.Factory(
        UserRepository, session_factory=db.provided.session
    )
    auth_service = providers.Factory(AuthService, user_repository=user_repository)
    user_service = providers.Factory(UserService, user_repository=user_repository)

    hospital_repository = providers.Factory(
        HospitalRepository, session_factory=db.provided.session
    )

    hospital_auth_service = providers.Factory(
        HospitalAuthService,
        hospital_repository=hospital_repository,
    )
    hospital_service = providers.Factory(
        HospitalService,
        hospital_repository=hospital_repository,
    )
