from app.repository.appointment_repository import AppointmentRepository
from app.repository.campaign_repository import CampaignRepository
from app.repository.donation_repository import DonationRepository
from app.repository.movement_repository import (
    BloodUnitMovementRepository,
    DonationMovementRepository,
)
from app.repository.form_repository import FormAnswerRepository, FormQuestionRepository
from app.repository.patient_repository import PatientRepository
from app.repository.transfusion_repository import TransfusionRepository
from app.services.appointment_service import AppointmentService
from app.services.campaign_service import CampaignService
from app.services.donation_service import DonationService
from dependency_injector import containers, providers

from app.core.config import configs
from app.core.database import Database
from app.repository.blood_request_repository import (
    BloodRequestItemRepository,
    BloodRequestRepository,
    BloodResponseRepository,
)
from app.repository.blood_test_repository import (
    BloodTestRepository,
    BloodTestTypeRepository,
)
from app.repository.blood_unit_repository import BloodUnitRepository
from app.repository.collection_center_repository import CollectionCenterRepository
from app.repository.region_repository import RegionRepository
from app.repository.hospital_repository import HospitalRepository
from app.repository.role_repository import (
    BloodbankRoleRepository,
    HospitalRoleRepository,
)
from app.repository.user_repository import (
    BloodbankUserRepository,
    DonorUserRepository,
    HospitalUserRepository,
)
from app.services.auth_service import (
    BloodbankAuthService,
    DonorAuthService,
    HospitalAuthService,
)
from app.services.blood_request_service import (
    BloodRequestItemService,
    BloodRequestService,
    BloodResponseService,
)
from app.services.blood_test_service import BloodTestService, BloodTestTypeService
from app.services.blood_unit_service import BloodUnitService
from app.services.collection_center_service import CollectionCenterService
from app.services.hospital_service import HospitalService
from app.services.movement_service import (
    BloodUnitMovementService,
    DonationMovementService,
)
from app.services.patient_service import PatientService
from app.services.region_service import RegionService
from app.services.role_service import BloodbankRoleService, HospitalRoleService
from app.services.transfusion_service import TransfusionService
from app.services.transfusion_service import TransfusionService
from app.services.form_service import FormAnswerService, FormQuestionService
from app.services.user_service import UserService
from app.repository.blood_demand_prediction_repository import (
    BloodDemandPredictionItemRepository,
    BloodDemandPredictionRepository,
)
from app.services.blood_demand_prediction_service import (
    BloodDemandPredictionItemService,
    BloodDemandPredictionService,
)


class Container(containers.DeclarativeContainer):
    wiring_config = containers.WiringConfiguration(
        modules=[
            "app.api.v1.endpoints.auth",
            "app.api.v1.endpoints.user",
            "app.api.v1.endpoints.region",
            "app.api.v1.endpoints.hospital",
            "app.api.v1.endpoints.hospital_staff",
            "app.api.v1.endpoints.role",
            "app.api.v1.endpoints.blood_request",
            "app.api.v1.endpoints.blood_demand_prediction",
            "app.api.v1.endpoints.blood_test",
            "app.api.v1.endpoints.blood_unit",
            "app.api.v1.endpoints.collection_center",
            "app.api.v1.endpoints.donation",
            "app.api.v1.endpoints.donation_movement",
            "app.api.v1.endpoints.blood_unit_movement",
            "app.api.v1.endpoints.patient",
            "app.api.v1.endpoints.transfusion",
            "app.api.v1.endpoints.fhir",
            "app.api.v1.endpoints.form",
            "app.api.v1.endpoints.appointment",
            "app.api.v1.endpoints.campaign",
            "app.core.dependencies",
        ]
    )

    db = providers.Singleton(Database, db_url=configs.DATABASE_URI)

    # =============================== Repositories =================================

    bloodbank_user_repository = providers.Factory(
        BloodbankUserRepository, session_factory=db.provided.session
    )
    hospital_user_repository = providers.Factory(
        HospitalUserRepository, session_factory=db.provided.session
    )
    donor_user_repository = providers.Factory(
        DonorUserRepository, session_factory=db.provided.session
    )
    region_repository = providers.Factory(
        RegionRepository, session_factory=db.provided.session
    )
    hospital_repository = providers.Factory(
        HospitalRepository,
        hospital_user_repository=hospital_user_repository,
        session_factory=db.provided.session,
    )
    blood_request_repository = providers.Factory(
        BloodRequestRepository, session_factory=db.provided.session
    )
    blood_request_item_repository = providers.Factory(
        BloodRequestItemRepository, session_factory=db.provided.session
    )
    blood_response_repository = providers.Factory(
        BloodResponseRepository, session_factory=db.provided.session
    )
    bloodbank_role_repository = providers.Factory(
        BloodbankRoleRepository, session_factory=db.provided.session
    )
    hospital_role_repository = providers.Factory(
        HospitalRoleRepository, session_factory=db.provided.session
    )
    blood_test_type_repository = providers.Factory(
        BloodTestTypeRepository, session_factory=db.provided.session
    )
    blood_test_repository = providers.Factory(
        BloodTestRepository, session_factory=db.provided.session
    )
    collection_center_repository = providers.Factory(
        CollectionCenterRepository, session_factory=db.provided.session
    )
    blood_unit_repository = providers.Factory(
        BloodUnitRepository, session_factory=db.provided.session
    )
    donation_repository = providers.Factory(
        DonationRepository, session_factory=db.provided.session
    )
    patient_repository = providers.Factory(
        PatientRepository, session_factory=db.provided.session
    )
    transfusion_repository = providers.Factory(
        TransfusionRepository, session_factory=db.provided.session
    )
    donation_movement_repository = providers.Factory(
        DonationMovementRepository, session_factory=db.provided.session
    )
    blood_unit_movement_repository = providers.Factory(
        BloodUnitMovementRepository, session_factory=db.provided.session
    )
    form_question_repository = providers.Factory(
        FormQuestionRepository, session_factory=db.provided.session
    )
    form_answer_repository = providers.Factory(
        FormAnswerRepository, session_factory=db.provided.session
    )
    appointment_repository = providers.Factory(
        AppointmentRepository, session_factory=db.provided.session
    )
    campaign_repository = providers.Factory(
        CampaignRepository, session_factory=db.provided.session
    )
    blood_demand_prediction_repository = providers.Factory(
        BloodDemandPredictionRepository, session_factory=db.provided.session
    )
    # blood_demand_prediction_item_repository = providers.Factory(
    #     BloodDemandPredictionItemRepository,
    #     session_factory=db.provided.session,
    # )

    # ================================== Services ====================================

    bloodbank_auth_service = providers.Factory(
        BloodbankAuthService, user_repository=bloodbank_user_repository
    )
    hospital_auth_service = providers.Factory(
        HospitalAuthService,
        user_repository=hospital_user_repository,
        hospital_repository=hospital_repository,
    )
    donor_auth_service = providers.Factory(
        DonorAuthService, user_repository=donor_user_repository
    )
    bloodbank_user_service = providers.Factory(
        UserService, user_repository=bloodbank_user_repository
    )
    hospital_user_service = providers.Factory(
        UserService, user_repository=hospital_user_repository
    )
    donor_user_service = providers.Factory(
        UserService, user_repository=donor_user_repository
    )
    region_service = providers.Factory(
        RegionService, region_repository=region_repository
    )
    bloodbank_role_service = providers.Factory(
        BloodbankRoleService, role_repository=bloodbank_role_repository
    )
    hospital_role_service = providers.Factory(
        HospitalRoleService, role_repository=hospital_role_repository
    )
    hospital_service = providers.Factory(
        HospitalService,
        hospital_repository=hospital_repository,
        hospital_user_repository=hospital_user_repository,
    )
    blood_request_service = providers.Factory(
        BloodRequestService, blood_request_repository=blood_request_repository
    )
    blood_request_item_service = providers.Factory(
        BloodRequestItemService,
        blood_request_item_repository=blood_request_item_repository,
    )
    blood_response_service = providers.Factory(
        BloodResponseService, blood_response_repository=blood_response_repository
    )
    blood_test_type_service = providers.Factory(
        BloodTestTypeService, blood_test_type_repository=blood_test_type_repository
    )
    blood_test_service = providers.Factory(
        BloodTestService, blood_test_repository=blood_test_repository
    )
    collection_center_service = providers.Factory(
        CollectionCenterService,
        collection_center_repository=collection_center_repository,
    )
    blood_unit_service = providers.Factory(
        BloodUnitService, blood_unit_repository=blood_unit_repository
    )
    donation_service = providers.Factory(
        DonationService,
        donation_repository=donation_repository,
        donor_user_repository=donor_user_repository,
    )
    patient_service = providers.Factory(
        PatientService, patient_repository=patient_repository
    )
    transfusion_service = providers.Factory(
        TransfusionService, transfusion_repository=transfusion_repository
    )
    donation_movement_service = providers.Factory(
        DonationMovementService,
        movement_repository=donation_movement_repository,
    )
    blood_unit_movement_service = providers.Factory(
        BloodUnitMovementService,
        movement_repository=blood_unit_movement_repository,
    )
    form_question_service = providers.Factory(
        FormQuestionService,
        form_question_reporitory=form_question_repository,
    )
    form_answer_service = providers.Factory(
        FormAnswerService,
        form_answer_reporitory=form_answer_repository,
    )
    appointment_service = providers.Factory(
        AppointmentService,
        appointment_repository=appointment_repository,
    )
    campaign_service = providers.Factory(
        CampaignService,
        campaign_repository=campaign_repository,
    )
    blood_demand_prediction_service = providers.Factory(
        BloodDemandPredictionService,
        blood_demand_prediction_repository=blood_demand_prediction_repository,
    )
    # blood_demand_prediction_item_service = providers.Factory(
    #     BloodDemandPredictionItemService,
    #     blood_demand_prediction_item_repository=blood_demand_prediction_item_repository,
    # )
