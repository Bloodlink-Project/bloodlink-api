from contextlib import AbstractContextManager
from typing import Any, Callable, Type, TypeVar, List
from uuid import UUID

from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session, joinedload
from sqlmodel import select

from app.core.config import configs
from app.core.exceptions import DuplicatedError, NotFoundError
from app.model.base_model import BaseModel
from app.util.query_builder import dict_to_sqlalchemy_filter_options

T = TypeVar("T", bound=BaseModel)


class BaseRepository:
    def __init__(
        self,
        session_factory: Callable[..., AbstractContextManager[Session]],
        model: Type[T],
    ) -> None:
        self.session_factory = session_factory
        self.model = model

    def read_by_options(self, schema: T, eager: bool = True) -> dict:
        with self.session_factory() as session:
            schema_as_dict: dict = schema.dict(exclude_none=True)
            ordering: str = schema_as_dict.get("ordering", configs.ORDERING)
            order_query = (
                getattr(self.model, ordering[1:]).desc()
                if ordering.startswith("-")
                else getattr(self.model, ordering).asc()
            )
            try:
                page = int(schema_as_dict.get("page", configs.PAGE))
                page_size = int(schema_as_dict.get("page_size", configs.PAGE_SIZE))
            except ValueError:
                page = configs.PAGE
                page_size = configs.PAGE_SIZE

            filter_options = dict_to_sqlalchemy_filter_options(
                self.model, schema.dict(exclude_none=True)
            )

            query = session.query(self.model)
            if eager:
                for eager in getattr(self.model, "eagers", []):
                    query = query.options(joinedload(getattr(self.model, eager)))
            filtered_query = query.filter(filter_options)
            query = filtered_query.order_by(order_query)

            if page_size == "all":
                query = query.all()
            else:
                query = query.limit(page_size).offset((page - 1) * page_size).all()
            total_count = filtered_query.count()
            return {
                "items": query,
                "search_options": {
                    "page": page,
                    "page_size": page_size,
                    "ordering": ordering,
                    "total_count": total_count,
                },
            }

    def read_by_id(self, id: UUID, eager: bool = True):
        with self.session_factory() as session:
            query = session.query(self.model)
            if eager:
                for eager in getattr(self.model, "eagers", []):
                    query = query.options(joinedload(getattr(self.model, eager)))

            query = query.filter(self.model.id == id).first()
            if not query:
                raise NotFoundError(detail=f"not found id : {id}")
            return query

    def create(self, schema: T):
        with self.session_factory() as session:
            query = self.model(**schema.dict())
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
                raise DuplicatedError(detail=str(e.orig)) from e

    def bulk_create(self, schemas: List[T]) -> List[T]:
        with self.session_factory() as session:
            try:
                instances = [self.model(**schema.dict()) for schema in schemas]
                session.add_all(instances)
                session.commit()

                ids = [instance.id for instance in instances]
                stmt = select(self.model).where(self.model.id.in_(ids))

                if hasattr(self.model, "eagers"):
                    for relationship in self.model.eagers:
                        stmt = stmt.options(
                            joinedload(getattr(self.model, relationship))
                        )

                results = (
                    session.execute(stmt.execution_options(populate_existing=True))
                    .unique()
                    .scalars()
                    .all()
                )
                for result in results:
                    session.refresh(result)
                return results
            except IntegrityError as e:
                raise DuplicatedError(detail=str(e.orig)) from e

    def update(self, id: UUID, schema: T):
        with self.session_factory() as session:
            try:
                session.query(self.model).filter(self.model.id == id).update(
                    schema.dict(exclude_none=True)
                )
                session.commit()
                return self.read_by_id(id)
            except IntegrityError as e:
                raise DuplicatedError(detail=str(e.orig)) from e

    def update_attr(self, id: UUID, column: str, value: Any, eager: bool = True):
        with self.session_factory() as session:
            session.query(self.model).filter(self.model.id == id).update(
                {column: value}
            )
            session.commit()

            # Fetch the updated record
            query = session.query(self.model).filter(self.model.id == id)

            # Apply eager loading if requested
            if eager:
                # Example: Eagerly load a relationship named `related_objects`
                query = query.options(joinedload(self.model.items))

            updated_record = query.one()
            return updated_record

    def whole_update(self, id: UUID, schema: T):
        with self.session_factory() as session:
            session.query(self.model).filter(self.model.id == id).update(schema.dict())
            session.commit()
            return self.read_by_id(id)

    def delete_by_id(self, id: UUID):
        with self.session_factory() as session:
            query = session.query(self.model).filter(self.model.id == id).first()
            if not query:
                raise NotFoundError(detail=f"not found id : {id}")
            session.delete(query)
            session.commit()

    def close_scoped_session(self):
        with self.session_factory() as session:
            return session.close()
