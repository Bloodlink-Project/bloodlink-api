from fastapi import APIRouter, Depends
from dependency_injector.wiring import Provide

from app.core.security import JWTBearer

from app.schema.form_schema import (
    FormAnswerFilter,
    FormQuestionCreate,
    FormQuestionFilter,
    FormQuestionUpdate,
    FormQuestionRead,
    FormAnswerCreate,
    FormAnswerUpdate,
    FormAnswerRead,
)
from app.schema.user_schema import User
from app.core.dependencies import get_current_super_user
from app.core.middleware import inject
from app.services.form_service import FormAnswerService, FormQuestionService
from app.core.container import Container


router = APIRouter(
    prefix="/form",
    tags=["Form"],
    # dependencies=[Depends(JWTBearer())],
)


# Form Question Endpoints
@router.get("/get_question/{id}", response_model=FormQuestionRead)
@inject
def get_question(
    id: str,
    service: FormQuestionService = Depends(Provide[Container.form_question_service]),
):
    """Get a specific form question by ID"""
    return service.get_by_id(id)

@router.get("/get_all_questions")
@inject
def get_all_forms(
    find_query: FormQuestionFilter = Depends(),
    service: FormQuestionService = Depends(
        Provide[Container.form_question_service]
    ),
):
    """Get list of forms"""
    return service.get_list(find_query)

@router.post("/create_question", response_model=FormQuestionRead)
@inject
def create_form_question(
    data: FormQuestionCreate,
    service: FormQuestionService = Depends(Provide[Container.form_question_service]),
):
    """Create a new form question"""
    return service.add(data)

@router.put("/update_question/{id}", response_model=FormQuestionRead)
@inject
def update_form_question(
    id: str,
    data: FormQuestionUpdate,
    service: FormQuestionService = Depends(Provide[Container.form_question_service]),
):
    """Update an existing form question"""
    return service.patch(id, data)

@router.delete("/delete_question/{id}")
@inject
def delete_form_question(
    id: str,
    service: FormQuestionService = Depends(Provide[Container.form_question_service]),
):
    """Delete a form question"""
    return service.remove_by_id(id)



# Form Answer Endpoints
@router.get("/get_answer/{id}", response_model=FormAnswerRead)
@inject
def get_answer(
    id: str,
    service: FormAnswerService = Depends(Provide[Container.form_answer_service]),
):
    """Get a specific form answer by ID"""
    return service.get_by_id(id)

@router.get("/get_all_answers")
@inject
def get_all_answers(
    find_query: FormAnswerFilter = Depends(),
    service: FormAnswerService = Depends(
        Provide[Container.form_answer_service]
    ),
):
    """Get list of form answers"""
    return service.get_list(find_query)

@router.post("/create_answer", response_model=FormAnswerRead)
@inject
def create_form_answer(
    data: FormAnswerCreate,
    service: FormAnswerService = Depends(Provide[Container.form_answer_service]),
):
    """Create a new form answer or update the existing one if it exists"""

    existing_answers = service.get_list(
        FormAnswerFilter(donor_id=data.donor_id, question_id=data.question_id)
    )

    if isinstance(existing_answers, dict) and "items" in existing_answers:
        answers = existing_answers["items"]
    else:
        answers = existing_answers or []

    if answers:
        existing = answers[0]
        return service.patch(existing.id, data)
    else:
        return service.add(data)


@router.put("/update_answer/{id}", response_model=FormAnswerRead)
@inject
def update_form_answer(
    id: str,
    data: FormAnswerUpdate,
    service: FormAnswerService = Depends(Provide[Container.form_answer_service]),
):
    """Update an existing form answer"""
    return service.patch(id, data)

@router.delete("/delete_answer/{id}")
@inject
def delete_form_answer(
    id: str,
    service: FormAnswerService = Depends(Provide[Container.form_answer_service]),
):
    """Delete a form answer"""
    return service.remove_by_id(id)