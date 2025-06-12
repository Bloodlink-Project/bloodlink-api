from contextlib import AbstractContextManager
from typing import Callable
from uuid import UUID

from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session, joinedload
from sqlalchemy import select
from pydantic import ValidationError

from app.core.exceptions import DuplicatedError
from app.model.transfusion import Transfusion
from app.model.blood_unit import BloodUnit
from app.model.donation import Donation
from app.repository.base_repository import BaseRepository
from app.util.query_builder import dict_to_sqlalchemy_filter_options


class TransfusionRepository(BaseRepository):
    def __init__(self, session_factory: Callable[..., AbstractContextManager[Session]]):
        self.session_factory = session_factory
        super().__init__(session_factory, Transfusion)

    def get_transfusions_by_donor_id(self, donor_id: UUID) -> list[Transfusion]:
        """
        Retrieve all transfusions associated with a specific donor ID.
        """
        with self.session_factory() as session:
            query = (
                session.query(self.model)
                .join(BloodUnit, BloodUnit.transfusion_id == Transfusion.id)
                .join(Donation, Donation.id == BloodUnit.donation_id)
                .filter(Donation.donor_id == donor_id)
            )
            # query = (
            #     select(self.model)
            #     .join(BloodUnit, BloodUnit.transfusion_id == Transfusion.id)
            #     .join(Donation, Donation.id == BloodUnit.donation_id)
            #     .where(Donation.donor_id == donor_id)
            # )

            for eager in getattr(self.model, "eagers", []):
                query = query.options(joinedload(getattr(self.model, eager)))

            result = query.all()

            total_count = len(result)
            print(result, "<<<<")
            return {
                "items": result,
                "search_options": {
                    "page": 1,
                    "page_size": total_count,
                    "ordering": "-id",
                    "total_count": total_count,
                },
            }

    def create(self, schema) -> Transfusion:
        with self.session_factory() as session:
            unit_ids = getattr(schema, "units", None)
            schema_dict = (
                schema.dict(exclude={"units"}, exclude_none=True)
                if unit_ids
                else schema.dict()
            )

            transfusion = self.model(**schema_dict)

            try:
                session.add(transfusion)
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
                        unit.transfusion_id = transfusion.id

                session.commit()

                stmt = select(self.model).where(self.model.id == transfusion.id)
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
