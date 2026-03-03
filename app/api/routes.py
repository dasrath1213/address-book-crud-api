from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.schemas.address import (
    AddressCreate,
    AddressUpdate,
    AddressResponse,
)
from app.services.address_service import AddressService

router = APIRouter(prefix="/addresses", tags=["Addresses"])


@router.post(
    "/",
    response_model=AddressResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_address(data: AddressCreate, db: Session = Depends(get_db)):
    return AddressService.create(db, data)


@router.get("/", response_model=list[AddressResponse])
def get_addresses(db: Session = Depends(get_db)):
    return AddressService.get_all(db)


@router.get("/{address_id}", response_model=AddressResponse)
def get_address(address_id: int, db: Session = Depends(get_db)):
    address = AddressService.get(db, address_id)
    if not address:
        raise HTTPException(status_code=404, detail="Address not found")
    return address


@router.put("/{address_id}", response_model=AddressResponse)
def update_address(
    address_id: int,
    data: AddressUpdate,
    db: Session = Depends(get_db),
):
    updated = AddressService.update(db, address_id, data)
    if not updated:
        raise HTTPException(status_code=404, detail="Address not found")
    return updated


@router.delete("/{address_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_address(address_id: int, db: Session = Depends(get_db)):
    deleted = AddressService.delete(db, address_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Address not found")
    return


@router.get("/search/")
def search_addresses(
    latitude: float,
    longitude: float,
    distance_km: float,
    db: Session = Depends(get_db),
):
    try:
        return AddressService.search_within_distance(
            db, latitude, longitude, distance_km
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))