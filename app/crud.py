import math
from sqlalchemy.orm import Session
from . import models, schemas


def create_address(db: Session, address: schemas.AddressCreate):
    db_address = models.Address(**address.model_dump())
    db.add(db_address)
    db.commit()
    db.refresh(db_address)
    return db_address


def get_address(db: Session, address_id: int):
    return db.query(models.Address).filter(models.Address.id == address_id).first()


def get_all_addresses(db: Session):
    return db.query(models.Address).all()


def update_address(db: Session, address_id: int, address: schemas.AddressUpdate):
    db_address = get_address(db, address_id)
    if not db_address:
        return None

    for key, value in address.model_dump().items():
        setattr(db_address, key, value)

    db.commit()
    db.refresh(db_address)
    return db_address


def delete_address(db: Session, address_id: int):
    db_address = get_address(db, address_id)
    if not db_address:
        return None

    db.delete(db_address)
    db.commit()
    return db_address


# Haversine formula to calculate distance between two lat/lon points
def calculate_distance(lat1, lon1, lat2, lon2):
    R = 6371  # Earth radius in kilometers

    phi1 = math.radians(lat1)
    phi2 = math.radians(lat2)
    delta_phi = math.radians(lat2 - lat1)
    delta_lambda = math.radians(lon2 - lon1)

    a = (
        math.sin(delta_phi / 2) ** 2
        + math.cos(phi1) * math.cos(phi2) * math.sin(delta_lambda / 2) ** 2
    )
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

    return R * c


def get_addresses_within_distance(db: Session, lat, lon, distance_km):
    addresses = get_all_addresses(db)
    results = []

    for address in addresses:
        dist = calculate_distance(
            lat, lon, address.latitude, address.longitude
        )
        if dist <= distance_km:
            results.append(address)

    return results