import logging
import math
from sqlalchemy.orm import Session
from app.db import models
from app.schemas.address import AddressCreate, AddressUpdate

logger = logging.getLogger(__name__)


class AddressService:
    """
    Service layer responsible for address-related business logic.
    """

    @staticmethod
    def create(db: Session, data: AddressCreate) -> models.Address:
        address = models.Address(**data.model_dump())
        db.add(address)

        try:
            db.commit()
            db.refresh(address)
            logger.info("Address created with id=%s", address.id)
            return address
        except Exception:
            db.rollback()
            logger.exception("Failed to create address")
            raise

    @staticmethod
    def get(db: Session, address_id: int) -> models.Address | None:
        return db.query(models.Address).filter(models.Address.id == address_id).first()

    @staticmethod
    def get_all(db: Session) -> list[models.Address]:
        return db.query(models.Address).all()

    @staticmethod
    def update(
        db: Session, address_id: int, data: AddressUpdate
    ) -> models.Address | None:

        address = AddressService.get(db, address_id)
        if not address:
            return None

        for key, value in data.model_dump().items():
            setattr(address, key, value)

        try:
            db.commit()
            db.refresh(address)
            logger.info("Address updated id=%s", address.id)
            return address
        except Exception:
            db.rollback()
            logger.exception("Failed to update address id=%s", address_id)
            raise

    @staticmethod
    def delete(db: Session, address_id: int) -> bool:
        address = AddressService.get(db, address_id)
        if not address:
            return False

        db.delete(address)
        db.commit()
        logger.info("Address deleted id=%s", address_id)
        return True

    @staticmethod
    def search_within_distance(
        db: Session, latitude: float, longitude: float, distance_km: float
    ) -> list[models.Address]:

        if distance_km <= 0:
            raise ValueError("Distance must be positive")

        addresses = AddressService.get_all(db)
        result = []

        for address in addresses:
            distance = AddressService._haversine(
                latitude,
                longitude,
                address.latitude,
                address.longitude,
            )

            if distance <= distance_km:
                result.append(address)

        return result

    @staticmethod
    def _haversine(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
        """
        Calculate distance between two points using Haversine formula.
        """
        R = 6371  # Earth radius in km

        d_lat = math.radians(lat2 - lat1)
        d_lon = math.radians(lon2 - lon1)

        a = (
            math.sin(d_lat / 2) ** 2
            + math.cos(math.radians(lat1))
            * math.cos(math.radians(lat2))
            * math.sin(d_lon / 2) ** 2
        )

        c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
        return R * c
    