from contextlib import AbstractContextManager
from datetime import datetime
from typing import Callable
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session, joinedload
from sqlmodel import select
from uuid import UUID

from app.core.exceptions import DuplicatedError
from app.model.blood_demand_predction import (
    BloodDemandPrediction,
    BloodDemandPredictionItem,
)
from app.model.enums import BloodGroup
from app.repository.base_repository import BaseRepository


class BloodDemandPredictionRepository(BaseRepository):
    def __init__(self, session_factory: Callable[..., AbstractContextManager[Session]]):
        self.session_factory = session_factory
        super().__init__(session_factory, BloodDemandPrediction)

    def get_by_hospital_id(self, hospital_id: UUID):
        with self.session_factory() as session:
            stmt = (
                select(self.model)
                .join(BloodDemandPredictionItem)
                .where(BloodDemandPredictionItem.hospital_id == hospital_id)
            )

            if hasattr(self.model, "eagers"):
                for relationship in self.model.eagers:
                    stmt = stmt.options(joinedload(getattr(self.model, relationship)))

            results = session.execute(stmt).unique().scalars().all()
            return {
                "items": results,
                "search_options": {
                    "page": 1,
                    "page_size": len(results),
                    "ordering": "-prediction_date",
                    "total_count": len(results),
                },
            }

    def create(self, schema):
        with self.session_factory() as session:
            blood_demand_prediction_dict = schema.dict()
            blood_demand_prediction_items = blood_demand_prediction_dict.pop(
                "items", []
            )

            query = self.model(**blood_demand_prediction_dict)
            query.prediction_date = datetime.utcnow()
            for item in blood_demand_prediction_items:
                # Convert all datetime objects in 'dates' to ISO strings
                if "dates" in item:
                    item["dates"] = [
                        d.isoformat() if hasattr(d, "isoformat") else d
                        for d in item["dates"]
                    ]
                query.items.append(BloodDemandPredictionItem(**item))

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


class BloodDemandPredictionItemRepository(BaseRepository):
    def __init__(self, session_factory: Callable[..., AbstractContextManager[Session]]):
        self.session_factory = session_factory
        super().__init__(session_factory, BloodDemandPredictionItem)
