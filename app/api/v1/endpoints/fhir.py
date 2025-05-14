from uuid import UUID

from dependency_injector.wiring import Provide
from fastapi import APIRouter, Depends, status, HTTPException
import httpx

from app.core.container import Container
from app.core.dependencies import get_current_user
from app.core.middleware import inject
from app.core.security import JWTBearer
from app.schema.fhir_schema import (
    FhirSession,
    FindPatients,
    GetFhirAppToken,
    RegisterFhirApp,
)
from app.schema.hospital_schema import (
    HospitalUpdate,
)
from app.schema.user_schema import User
from app.services.hospital_service import HospitalService
from app.core.config import configs

router = APIRouter(prefix="/fhir", tags=["FHIR"], dependencies=[Depends(JWTBearer())])


@router.get("/{hospital_id}/patients")
@inject
def get_hospitals(
    hospital_id: UUID,
    find_query: FindPatients = Depends(),
    service: HospitalService = Depends(Provide[Container.hospital_service]),
    current_user: User = Depends(get_current_user),
):
    """Get list of patients from FHIR server"""

    hospital = service.get_by_id(hospital_id)
    if not hospital:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Hospital not found",
        )

    try:
        with httpx.Client() as client:
            response = client.get(
                f"{hospital.fhir_url}/apis/default/fhir/Patient",
                headers={"Authorization": f"Bearer {find_query.access_token}"},
                timeout=configs.FHIR_TIMEOUT,
            )

        if response.status_code != 200:
            raise HTTPException(
                status_code=response.status_code,
                detail="Failed to fetch patients from FHIR server",
            )

        return response.json()

    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"An error occurred: {str(e)}",
        ) from e


@router.post("/{hospital_id}/register")
@inject
def register_emr(
    hospital_id: UUID,
    credentials: RegisterFhirApp,
    service: HospitalService = Depends(Provide[Container.hospital_service]),
    current_user: User = Depends(get_current_user),
):
    hospital = service.get_by_id(hospital_id)
    if not hospital:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Hospital not found",
        )

    try:

        payload = {
            "application_type": "private",
            "redirect_uris": [configs.CLIENT_URL],
            "post_logout_redirect_uris": [configs.CLIENT_URL],
            "initiate_login_uri": configs.CLIENT_URL,
            "client_name": f"Bloodlink - {hospital.name}",
            "token_endpoint_auth_method": "client_secret_post",
            "scope": "openid api:oemr api:fhir api:port api:pofh user/Patient.read patient/Patient.read",
        }

        with httpx.Client() as client:
            response = client.post(
                f"{credentials.emr_base_url}/oauth2/default/registration",
                headers={"Content-Type": "application/json"},
                json=payload,
                timeout=configs.FHIR_TIMEOUT,
            )

            data = response.json()

            service.patch(
                hospital_id,
                HospitalUpdate(
                    fhir_url=credentials.emr_base_url, client_id=data.get("client_id")
                ),
            )

        return data

    except Exception as e:
        print(e)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"An error occurred: {str(e)}",
        ) from e


@router.post("/{hospital_id}/token", response_model=FhirSession)
@inject
def get_token(
    hospital_id: UUID,
    credentials: GetFhirAppToken,
    service: HospitalService = Depends(Provide[Container.hospital_service]),
    current_user: User = Depends(get_current_user),
):
    """Get token from EMR server"""

    hospital = service.get_by_id(hospital_id)
    if not hospital:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Hospital not found",
        )

    if not hospital.fhir_url or not hospital.client_id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Hospital does not have a FHIR URL or client ID",
        )

    params = {
        "client_id": hospital.client_id,
        "username": credentials.username,
        "password": credentials.password,
        "grant_type": "password",
        "scope": "openid api:oemr api:fhir api:port api:pofh user/Patient.read",
        "user_role": "users",
    }

    try:
        with httpx.Client() as client:
            token_response = client.post(
                f"{hospital.fhir_url}/oauth2/default/token",
                data=params,
                headers={"Content-Type": "application/x-www-form-urlencoded"},
                timeout=configs.FHIR_TIMEOUT,
            )

        if token_response.status_code != 200:
            raise HTTPException(
                status_code=token_response.status_code,
                detail="Failed to fetch token from EMR server",
            )

        data = token_response.json()

        session = FhirSession(
            client_id=hospital.client_id,
            url=hospital.fhir_url,
            access_token=data.get("access_token"),
            refresh_token=data.get("refresh_token"),
        )

        return session

    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"An error occurred: {str(e)}",
        ) from e
