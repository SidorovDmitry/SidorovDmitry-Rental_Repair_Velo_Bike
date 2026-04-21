from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List, Any

from app.api import deps
from app.services.rental import RentalService
from app.schemas.rental import RentalCreate, RentalUpdate, RentalOut
from app.models.user import User

router = APIRouter()


@router.get("/", response_model=List[RentalOut])
def get_rentals(
        db: Session = Depends(deps.get_db),
        current_user: User = Depends(deps.get_current_user),
        skip: int = 0,
        limit: int = 100,
        active_only: bool = False
) -> Any:
    """
    Get all rentals (admin sees all, user sees only their own)
    """
    if current_user.is_admin:
        rentals = rental_crud.get_multi(db, skip=skip, limit=limit)
    else:
        rentals = rental_crud.get_user_rentals(
            db,
            user_id=current_user.id,
            skip=skip,
            limit=limit,
            active_only=active_only
        )

    return rentals


@router.post("/", response_model=RentalOut, status_code=status.HTTP_201_CREATED)
def start_rental(
        *,
        db: Session = Depends(deps.get_db),
        current_user: User = Depends(deps.get_current_active_user),
        bike_id: int,
        location_id: int
) -> Any:
    """
    Start a new rental
    """
    service = RentalService(db)
    rental = service.start_rental(current_user, bike_id, location_id)
    return rental


@router.post("/{rental_id}/finish", response_model=RentalOut)
def finish_rental(
        *,
        db: Session = Depends(deps.get_db),
        current_user: User = Depends(deps.get_current_active_user),
        rental_id: int,
        end_location_id: int = None
) -> Any:
    """
    Finish an active rental
    """
    service = RentalService(db)
    rental = service.finish_rental(rental_id, end_location_id)

    # Проверяем, что пользователь завершает свою аренду
    if not current_user.is_admin and rental.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not enough permissions"
        )

    return rental


@router.get("/active", response_model=List[RentalOut])
def get_active_rentals(
        db: Session = Depends(deps.get_db),
        current_user: User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Get current user's active rentals
    """
    service = RentalService(db)
    rentals = service.get_user_active_rentals(current_user.id)
    return rentals


@router.get("/{rental_id}", response_model=RentalOut)
def get_rental(
        rental_id: int,
        db: Session = Depends(deps.get_db),
        current_user: User = Depends(deps.get_current_user),
) -> Any:
    """
    Get rental by ID
    """
    rental = rental_crud.get(db, id=rental_id)
    if not rental:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Rental not found"
        )

    # Проверяем права доступа
    if not current_user.is_admin and rental.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not enough permissions"
        )

    return rental