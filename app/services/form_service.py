from app.model.form import FormAnswer
from app.repository.form_repository import FormAnswerRepository, FormQuestionRepository
from app.schema.form_schema import FormAnswerCreate, FormAnswerFilter, FormAnswerRead
from app.services.base_service import BaseService


class FormQuestionService(BaseService):
    def __init__(
        self, 
        form_question_reporitory: FormQuestionRepository, 
    ):
        super().__init__(form_question_reporitory)
        self.form_question_reporitory = form_question_reporitory


class FormAnswerService(BaseService):
    def __init__(
        self, 
        form_answer_reporitory: FormAnswerRepository
    ):
        super().__init__(form_answer_reporitory)
        self.form_answer_reporitory = form_answer_reporitory


