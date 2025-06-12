from fastapi import APIRouter, Depends, HTTPException, status
from dependency_injector.wiring import Provide, inject
from uuid import UUID
from app.core.container import Container
from app.schema.blood_demand_prediction_schema import (
    BloodDemandPrediction,
    BloodDemandPredictionCreate,
    FindBloodDemandPrediction,
    FindBloodDemandPredictionResult,
)
from app.services.blood_demand_prediction_service import BloodDemandPredictionService

router = APIRouter(prefix="/blood-demand-prediction", tags=["Blood Demand Prediction"])


@router.post(
    "/", response_model=BloodDemandPrediction, status_code=status.HTTP_201_CREATED
)
@inject
def create_blood_demand_prediction(
    schema: BloodDemandPredictionCreate,
    service: BloodDemandPredictionService = Depends(
        Provide[Container.blood_demand_prediction_service]
    ),
):
    return service.add(schema)


@router.get("/", response_model=FindBloodDemandPredictionResult)
@inject
def list_blood_demand_predictions(
    find: FindBloodDemandPrediction = Depends(),
    service: BloodDemandPredictionService = Depends(
        Provide[Container.blood_demand_prediction_service]
    ),
):
    return service.get_list(find)


@router.get("/hospital/{hospital_id}", response_model=FindBloodDemandPredictionResult)
@inject
def get_blood_demand_predictions_by_hospital(
    hospital_id: UUID,
    service: BloodDemandPredictionService = Depends(
        Provide[Container.blood_demand_prediction_service]
    ),
):
    return service.get_by_hospital_id(hospital_id)


@router.get("/prediction/{prediction_id}", response_model=BloodDemandPrediction)
@inject
def get_blood_demand_prediction(
    prediction_id: UUID,
    service: BloodDemandPredictionService = Depends(
        Provide[Container.blood_demand_prediction_service]
    ),
):
    prediction = service.get_by_id(prediction_id)
    if not prediction:
        raise HTTPException(status_code=404, detail="Prediction not found")
    return prediction
