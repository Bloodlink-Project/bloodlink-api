from contextlib import AbstractContextManager
from datetime import datetime
from typing import Callable
from uuid import UUID

from sqlmodel import Session
from sqlalchemy.orm import joinedload
from app.model.enums import EntityType, MovementStatus
from app.model.movement import DonationMovement, BloodUnitMovement
from app.repository.base_repository import BaseRepository
from app.util.query_builder import dict_to_sqlalchemy_filter_options


class DonationMovementRepository(BaseRepository):
    def __init__(self, session_factory: Callable[..., AbstractContextManager[Session]]):
        self.session_factory = session_factory
        super().__init__(session_factory, DonationMovement)

    def sender_confirmation(self, tracking_id: UUID, confirmed_by_id: UUID):
        with self.session_factory() as session:
            movements = (
                session.query(DonationMovement).filter_by(tracking_id=tracking_id).all()
            )

            if not movements:
                raise ValueError("No movements found with this tracking ID")

            for movement in movements:
                movement.sender_confirmed = True
                movement.sender_confirmed_at = datetime.utcnow()
                movement.sender_confirmed_by_id = confirmed_by_id
                movement.status = MovementStatus.READY_FOR_PICKUP

            session.commit()
            return movements

    def assign_carrier(self, tracking_id: UUID, carrier_id: UUID):
        with self.session_factory() as session:
            movements = (
                session.query(DonationMovement).filter_by(tracking_id=tracking_id).all()
            )

            if not movements:
                raise ValueError("No movements found with this tracking ID")

            for movement in movements:
                movement.carrier_id = carrier_id

            session.commit()
            return movements

    def pickup_confirmation(self, tracking_id: UUID):
        with self.session_factory() as session:
            movements = (
                session.query(DonationMovement).filter_by(tracking_id=tracking_id).all()
            )

            if not movements:
                raise ValueError("No movements found with this tracking ID")

            for movement in movements:
                movement.carrier_confirmed_pickup = True
                movement.carrier_confirmed_pickup_at = datetime.utcnow()
                movement.status = MovementStatus.IN_TRANSIT

            session.commit()
            return movements

    def delivery_confirmation(self, tracking_id: UUID):
        with self.session_factory() as session:
            movements = (
                session.query(DonationMovement).filter_by(tracking_id=tracking_id).all()
            )

            if not movements:
                raise ValueError("No movements found with this tracking ID")

            for movement in movements:
                movement.carrier_confirmed_delivery = True
                movement.carrier_confirmed_delivery_at = datetime.utcnow()
                movement.status = MovementStatus.READY_FOR_RECEIVE

            session.commit()
            return movements

    def receiver_confirmation(self, tracking_id: UUID, confirmed_by_id: UUID):
        with self.session_factory() as session:
            query = session.query(DonationMovement).filter_by(tracking_id=tracking_id)
            movements: list[DonationMovement] = query.options(
                joinedload(getattr(DonationMovement, "donation"))
            ).all()

            if not movements:
                raise ValueError("No movements found with this tracking ID")

            for movement in movements:
                movement.receiver_confirmed = True
                movement.receiver_confirmed_at = datetime.utcnow()
                movement.receiver_confirmed_by_id = confirmed_by_id
                movement.status = MovementStatus.COMPLETED

                if movement.to_type == EntityType.BLOODBANK:
                    movement.donation.current_bloodbank_id = movement.to_bloodbank_id
                    movement.donation.current_location_type = movement.to_type
                elif movement.to_type == EntityType.COLLECTION_CENTER:
                    movement.donation.current_collection_center_id = (
                        movement.to_collection_center_id
                    )
                    movement.donation.current_location_type = movement.to_type

            session.commit()
            return movements

    def get_unique_tracking_ids(self, schema: DonationMovement = None):
        with self.session_factory() as session:
            filter_options = dict_to_sqlalchemy_filter_options(
                self.model, schema.dict(exclude_none=True)
            )
            query = session.query(DonationMovement)
            for eager in getattr(self.model, "eagers", []):
                query = query.options(joinedload(getattr(self.model, eager)))

            query = query.filter(filter_options).distinct(DonationMovement.tracking_id)

            total_count = query.count()
            query = query.all()
            return {
                "items": query,
                "search_options": {
                    "page": 1,
                    "page_size": total_count,
                    "ordering": "tracking_id",
                    "total_count": total_count,
                },
            }

    def cancel_movement(self, tracking_id: UUID):
        with self.session_factory() as session:
            movements = (
                session.query(DonationMovement).filter_by(tracking_id=tracking_id).all()
            )

            if not movements:
                raise ValueError("No movements found with this tracking ID")

            for movement in movements:
                movement.status = MovementStatus.CANCELLED
            session.commit()
            return movements


class BloodUnitMovementRepository(BaseRepository):
    def __init__(self, session_factory: Callable[..., AbstractContextManager[Session]]):
        self.session_factory = session_factory
        super().__init__(session_factory, BloodUnitMovement)

    def sender_confirmation(self, tracking_id: UUID, confirmed_by_id: UUID):
        with self.session_factory() as session:
            movements = (
                session.query(BloodUnitMovement)
                .filter_by(tracking_id=tracking_id)
                .all()
            )

            if not movements:
                raise ValueError("No movements found with this tracking ID")

            for movement in movements:
                movement.sender_confirmed = True
                movement.sender_confirmed_at = datetime.utcnow()
                movement.sender_confirmed_by_id = confirmed_by_id
                movement.status = MovementStatus.READY_FOR_PICKUP

            session.commit()
            return movements

    def assign_carrier(self, tracking_id: UUID, carrier_id: UUID):
        with self.session_factory() as session:
            movements = (
                session.query(BloodUnitMovement)
                .filter_by(tracking_id=tracking_id)
                .all()
            )

            if not movements:
                raise ValueError("No movements found with this tracking ID")

            for movement in movements:
                movement.carrier_id = carrier_id

            session.commit()
            return movements

    def pickup_confirmation(self, tracking_id: UUID):
        with self.session_factory() as session:
            movements = (
                session.query(BloodUnitMovement)
                .filter_by(tracking_id=tracking_id)
                .all()
            )

            if not movements:
                raise ValueError("No movements found with this tracking ID")

            for movement in movements:
                movement.carrier_confirmed_pickup = True
                movement.carrier_confirmed_pickup_at = datetime.utcnow()
                movement.status = MovementStatus.IN_TRANSIT

            session.commit()
            return movements

    def delivery_confirmation(self, tracking_id: UUID):
        with self.session_factory() as session:
            movements = (
                session.query(BloodUnitMovement)
                .filter_by(tracking_id=tracking_id)
                .all()
            )

            if not movements:
                raise ValueError("No movements found with this tracking ID")

            for movement in movements:
                movement.carrier_confirmed_delivery = True
                movement.carrier_confirmed_delivery_at = datetime.utcnow()
                movement.status = MovementStatus.READY_FOR_RECEIVE

            session.commit()
            return movements

    def receiver_confirmation(self, tracking_id: UUID, confirmed_by_id: UUID):
        with self.session_factory() as session:
            query = session.query(BloodUnitMovement).filter_by(tracking_id=tracking_id)
            movements: list[BloodUnitMovement] = query.options(
                joinedload(getattr(BloodUnitMovement, "unit"))
            ).all()

            if not movements:
                raise ValueError("No movements found with this tracking ID")

            for movement in movements:
                movement.receiver_confirmed = True
                movement.receiver_confirmed_at = datetime.utcnow()
                movement.receiver_hospital_confirmed_by_id = confirmed_by_id
                movement.status = MovementStatus.COMPLETED

                if movement.to_type == EntityType.BLOODBANK:
                    movement.unit.current_bloodbank_id = movement.to_bloodbank_id
                    movement.unit.current_location_type = movement.to_type
                elif movement.to_type == EntityType.HOSPITAL:
                    movement.unit.current_hospital_id = movement.to_hospital_id
                    movement.unit.current_location_type = movement.to_type

            session.commit()
            return movements

    def get_unique_tracking_ids(self, schema: BloodUnitMovement = None):
        with self.session_factory() as session:
            filter_options = dict_to_sqlalchemy_filter_options(
                self.model, schema.dict(exclude_none=True)
            )
            query = session.query(BloodUnitMovement)
            for eager in getattr(self.model, "eagers", []):
                query = query.options(joinedload(getattr(self.model, eager)))

            query = query.filter(filter_options).distinct(BloodUnitMovement.tracking_id)

            total_count = query.count()
            query = query.all()
            return {
                "items": query,
                "search_options": {
                    "page": 1,
                    "page_size": total_count,
                    "ordering": "tracking_id",
                    "total_count": total_count,
                },
            }

    def cancel_movement(self, tracking_id: UUID):
        with self.session_factory() as session:
            movements = (
                session.query(BloodUnitMovement)
                .filter_by(tracking_id=tracking_id)
                .all()
            )

            if not movements:
                raise ValueError("No movements found with this tracking ID")

            for movement in movements:
                movement.status = MovementStatus.CANCELLED
            session.commit()
            return movements
