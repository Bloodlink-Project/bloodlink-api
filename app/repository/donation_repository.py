from contextlib import AbstractContextManager
from typing import Callable
from sqlalchemy.orm import Session, joinedload
from app.model.donation import Donation
from app.repository.base_repository import BaseRepository
from sqlmodel import select

class DonationRepository(BaseRepository):
    def __init__(self, session_factory: Callable[..., AbstractContextManager[Session]]):
        self.session_factory = session_factory
        super().__init__(session_factory, Donation) 

    def get_by_id_with_eagers(self, donation_id):
        with self.session_factory() as session:
            stmt = select(Donation).where(Donation.id == donation_id)

            if hasattr(Donation, "eagers"):
                for relationship in Donation.eagers:
                    stmt = stmt.options(joinedload(getattr(Donation, relationship)))

            result = (
                session.execute(stmt.execution_options(populate_existing=True))
                .unique()
                .scalar_one_or_none()
            )
            return result