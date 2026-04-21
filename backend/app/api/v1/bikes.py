from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List, Optional, Any

from app.api import deps
from app.crud.bike import bike_crud
from app.schemas.bike import BikeCreate, BikeUpdate, BikeOut
from app.models.user import User
from app.models.bike import BikeStatus

router = APIRouter()


@router.get("/", response_model=List[BikeOut])
def get_bikes(
        db: Session = Depends(deps.get_db),
        skip: int = Query(0, ge=0),
        limit: int = Query(100, ge=1, le=100),
        status: Optional[BikeStatus] = None,
        location_id: Optional[int] = None,
        available_only: bool = False
) -> Any:
    """
    Get all bikes with optional filters
    """
    bikes = bike_crud.get_filtered(
        db,
        skip=skip,
        limit=limit,
        status=status,
        location_id=location_id,
        available_only=available_only
    )
    return bikes


@router.post("/", response_model=BikeOut, status_code=status.HTTP_201_CREATED)
def create_bike(
        *,
        db: Session = Depends(deps.get_db),
        bike_in: BikeCreate,
        current_user: User = Depends(deps.get_current_admin_user)
) -> Any:
    """
    Create new bike (admin only)
    """
    bike = bike_crud.create(db, obj_in=bike_in)
    return bike


@router.get("/{bike_id}", response_model=BikeOut)
def get_bike(
        bike_id: int,
        db: Session = Depends(deps.get_db),
) -> Any:
    """
    Get bike by ID
    """
    bike = bike_crud.get(db, id=bike_id)
    if not bike:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Bike not found"
        )
    return bike


@router.put("/{bike_id}", response_model=BikeOut)
def update_bike(
        *,
        db: Session = Depends(deps.get_db),
        bike_id: int,
        bike_in: BikeUpdate,
        current_user: User = Depends(deps.get_current_admin_user)
) -> Any:
    """
    Update bike (admin only)
    """
    bike = bike_crud.get(db, id=bike_id)
    if not bike:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Bike not found"
        )

    bike = bike_crud.update(db, db_obj=bike, obj_in=bike_in)
    return bike


@router.delete("/{bike_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_bike(
        *,
        db: Session = Depends(deps.get_db),
        bike_id: int,
        current_user: User = Depends(deps.get_current_admin_user)
) -> None:
    """
    Delete bike (admin only)
    """
    bike = bike_crud.get(db, id=bike_id)
    if not bike:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Bike not found"
        )

    bike_crud.delete(db, id=bike_id)


@router.post("/{bike_id}/maintenance")
def set_maintenance(
        *,
        db: Session = Depends(deps.get_db),
        bike_id: int,
        current_user: User = Depends(deps.get_current_admin_user)
) -> Any:
    """
    Set bike to maintenance mode (admin only)
    """
    bike = bike_crud.set_maintenance(db, bike_id=bike_id)
    return {"message": f"Bike {bike_id} is now in maintenance", "status": bike.status}
