from contextlib import AbstractContextManager
from typing import Callable
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session, joinedload
from sqlmodel import select

from app.core.exceptions import DuplicatedError
from app.model.blood_request import BloodRequest, BloodRequestItem
from app.model.enums import BloodRequestStatus
from app.repository.base_repository import BaseRepository


class BloodRequestRepository(BaseRepository):
    def __init__(
        self, session_factory: Callable[..., AbstractContextManager[Session]]
    ) -> None:
        self.session_factory = session_factory
        super().__init__(session_factory, BloodRequest)

    def create(self, schema):
        with self.session_factory() as session:
            blood_request_dict = schema.dict()
            blood_request_items = blood_request_dict.pop("items", [])

            query = self.model(**blood_request_dict)
            query.status = BloodRequestStatus.PENDING

            for item in blood_request_items:
                query.items.append(BloodRequestItem(**item))

            try:
                session.add(query)
                session.commit()

                stmt = select(self.model).where(self.model.id == query.id)

                if hasattr(self.model, "eagers"):
                    for relationship in self.model.eagers:
                        stmt = stmt.options(
                            joinedload(getattr(self.model, relationship))
                        )

                result = (
                    session.execute(stmt.execution_options(populate_existing=True))
                    .unique()
                    .scalar_one()
                )
                session.refresh(result)
                return result
            except IntegrityError as e:
                raise DuplicatedError(detail=str(e.orig))


class BloodRequestItemRepository(BaseRepository):
    def __init__(
        self, session_factory: Callable[..., AbstractContextManager[Session]]
    ) -> None:
        super().__init__(session_factory, BloodRequestItem)
