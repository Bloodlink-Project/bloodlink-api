from contextlib import AbstractContextManager
from typing import Callable
from uuid import UUID
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session, joinedload
from sqlmodel import select

from app.core.exceptions import DuplicatedError, NotFoundError, ValidationError
from app.model.blood_request import BloodRequest, BloodRequestItem, BloodResponse
from app.model.blood_unit import BloodUnit
from app.model.enums import BloodRequestStatus
from app.repository.base_repository import BaseRepository
from app.util.query_builder import dict_to_sqlalchemy_filter_options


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

    def update(self, id: UUID, schema):
        with self.session_factory() as session:
            blood_request_dict = schema.dict()
            blood_request_items = blood_request_dict.pop("items", [])

            # Fetch the request
            request = session.query(self.model).filter(self.model.id == id).first()
            if not request:
                raise NotFoundError(f"BloodRequest with id {id} not found")

            # Update scalar fields
            for key, value in blood_request_dict.items():
                setattr(request, key, value)

            # Replace items (clear and append new ones)
            request.items.clear()
            for item in blood_request_items:
                request.items.append(BloodRequestItem(**item))

            try:
                session.add(request)
                session.commit()

                # Reload with eager relationships
                stmt = select(self.model).where(self.model.id == id)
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
                raise DuplicatedError(detail=str(e.orig)) from e

    def approve_request(self, id: UUID):
        with self.session_factory() as session:
            request = session.query(self.model).filter(self.model.id == id).first()
            if not request:
                raise NotFoundError(f"BloodRequest with id {id} not found")

            if request.status != BloodRequestStatus.PENDING:
                raise ValidationError(
                    detail=f"Cannot approve request with status: {request.status}"
                )

            request.status = BloodRequestStatus.APPROVED

            session.add(request)
            session.commit()
            return self.read_by_id(id)

    def reject_request(self, id: UUID, reason: str):
        with self.session_factory() as session:
            request = session.query(self.model).filter(self.model.id == id).first()
            if not request:
                raise NotFoundError(f"BloodRequest with id {id} not found")

            request.status = BloodRequestStatus.REJECTED
            request.rejected_reason = reason
            session.add(request)
            session.commit()
            return request


class BloodRequestItemRepository(BaseRepository):
    def __init__(
        self, session_factory: Callable[..., AbstractContextManager[Session]]
    ) -> None:
        super().__init__(session_factory, BloodRequestItem)


class BloodResponseRepository(BaseRepository):
    def __init__(
        self, session_factory: Callable[..., AbstractContextManager[Session]]
    ) -> None:
        super().__init__(session_factory, BloodResponse)

    def create(self, schema) -> BloodResponse:
        with self.session_factory() as session:
            unit_ids = getattr(schema, "units", None)
            schema_dict = (
                schema.dict(exclude={"units"}, exclude_none=True)
                if unit_ids
                else schema.dict()
            )

            response = self.model(**schema_dict)

            try:
                session.add(response)
                session.flush()

                if unit_ids:
                    filter_options = dict_to_sqlalchemy_filter_options(
                        BloodUnit,
                        {"id__in": ",".join(map(str, unit_ids))},
                    )

                    units = session.query(BloodUnit).filter(filter_options).all()
                    if len(units) != len(unit_ids):
                        raise ValueError(
                            "Some blood units not found or already assigned"
                        )

                    for unit in units:
                        unit.response_id = response.id

                session.commit()

                stmt = select(self.model).where(self.model.id == response.id)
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
                session.rollback()
                raise DuplicatedError(detail=str(e.orig)) from e
            except ValueError as e:
                session.rollback()
                raise ValidationError(detail=str(e)) from e
