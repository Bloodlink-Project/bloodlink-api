from contextlib import AbstractContextManager
from typing import Callable
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session, joinedload
from uuid import UUID

from app.core.exceptions import DuplicatedError, NotFoundError
from app.model.blood_request import BloodRequest, BloodRequestItem
from app.repository.base_repository import BaseRepository


class BloodRequestRepository(BaseRepository):
    def __init__(
        self, session_factory: Callable[..., AbstractContextManager[Session]]
    ) -> None:
        self.session_factory = session_factory
        super().__init__(session_factory, BloodRequest)


# class BloodRequestRepository(BaseRepository):
#     def __init__(
#         self, session_factory: Callable[..., AbstractContextManager[Session]]
#     ) -> None:
#         self.session_factory = session_factory
#         super().__init__(session_factory, BloodRequest)

#     def create(self, schema):
#         with self.session_factory() as session:
#             # Convert the schema to a SQLAlchemy model instance
#             query = self.model(**schema.dict())
#             try:
#                 session.add(query)
#                 session.commit()
#                 session.refresh(query)

#                 # Eager load the `items` relationship
#                 result = (
#                     session.query(self.model)
#                     .options(joinedload(self.model.items))
#                     .filter_by(id=query.id)
#                     .first()
#                 )
#                 return result
#             except IntegrityError as e:
#                 raise DuplicatedError(detail=str(e.orig))

#     def read_by_options(self, schema, eager: bool = False):
#         with self.session_factory() as session:
#             schema_as_dict = schema.dict(exclude_none=True)
#             ordering = schema_as_dict.get("ordering", "-created_at")
#             order_query = (
#                 getattr(self.model, ordering[1:]).desc()
#                 if ordering.startswith("-")
#                 else getattr(self.model, ordering).asc()
#             )

#             query = session.query(self.model)
#             if eager:
#                 query = query.options(joinedload(self.model.items))

#             # Handle date range filters
#             filter_options = {}
#             for key, value in schema_as_dict.items():
#                 if key.endswith("__gte"):
#                     field = key.replace("__gte", "")
#                     filter_options[getattr(self.model, field) >= value] = True
#                 elif key.endswith("__lte"):
#                     field = key.replace("__lte", "")
#                     filter_options[getattr(self.model, field) <= value] = True
#                 elif key not in ["ordering", "page", "page_size"]:
#                     filter_options[getattr(self.model, key) == value] = True

#             filtered_query = query.filter(*[k for k, v in filter_options.items() if v])
#             query = filtered_query.order_by(order_query)

#             page = schema_as_dict.get("page", 1)
#             page_size = schema_as_dict.get("page_size", 10)

#             if page_size == "all":
#                 results = query.all()
#             else:
#                 results = query.limit(page_size).offset((page - 1) * page_size).all()

#             total_count = filtered_query.count()

#             return {
#                 "items": results,
#                 "search_options": {
#                     "page": page,
#                     "page_size": page_size,
#                     "ordering": ordering,
#                     "total_count": total_count,
#                 },
#             }

#     def read_by_id(self, id: UUID, eager: bool = False):
#         with self.session_factory() as session:
#             query = session.query(self.model)
#             if eager:
#                 query = query.options(joinedload(self.model.items))

#             result = query.filter(self.model.id == id).first()
#             if not result:
#                 raise NotFoundError(detail=f"not found id : {id}")
#             return result


class BloodRequestItemRepository(BaseRepository):
    def __init__(
        self, session_factory: Callable[..., AbstractContextManager[Session]]
    ) -> None:
        super().__init__(session_factory, BloodRequestItem)
