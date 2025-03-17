from contextlib import AbstractContextManager
from typing import Callable
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session, joinedload

from app.core.exceptions import DuplicatedError, NotFoundError
from app.model.blood_request import BloodRequestGroup, BloodRequestItem
from app.repository.base_repository import BaseRepository


class BloodRequestRepository(BaseRepository):
    def __init__(
        self, session_factory: Callable[..., AbstractContextManager[Session]]
    ) -> None:
        self.session_factory = session_factory
        super().__init__(session_factory, BloodRequestGroup)

    def create(self, schema):
        with self.session_factory() as session:
            # Convert the schema to a SQLAlchemy model instance
            query = self.model(**schema.dict())
            try:
                session.add(query)
                session.commit()
                session.refresh(query)
                
                # Eager load the `items` relationship
                result = session.query(self.model).options(joinedload(self.model.items)).filter_by(id=query.id).first()
                return result
            except IntegrityError as e:
                raise DuplicatedError(detail=str(e.orig))


class BloodRequestItemRepository(BaseRepository):
    def __init__(
        self, session_factory: Callable[..., AbstractContextManager[Session]]
    ) -> None:
        super().__init__(session_factory, BloodRequestItem)
