from sqlalchemy.orm import Session
from sqlalchemy import and_
from datetime import datetime
from typing import Optional, List
from app.crud.base import CRUDBase
from app.models.rental import Rental
from app.models.bike import Bike, BikeStatus
from app.schemas.rental import RentalCreate, RentalUpdate
from fastapi import HTTPException, status


class CRUDRental(CRUDBase[Rental, RentalCreate, RentalUpdate]):
    def create_with_check(self, db: Session, *, obj_in: RentalCreate) -> Rental:
        # Проверяем, доступен ли велосипед
        bike = db.query(Bike).filter(Bike.id == obj_in.bike_id).first()
        if not bike:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Bike not found"
            )

        if bike.status != BikeStatus.AVAILABLE:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Bike is not available. Current status: {bike.status.value}"
            )

        # Проверяем, нет ли активных аренд у этого велосипеда
        active_rental = db.query(Rental).filter(
            and_(
                Rental.bike_id == obj_in.bike_id,
                Rental.end_time.is_(None)
            )
        ).first()

        if active_rental:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Bike is already rented"
            )

        # Обновляем статус велосипеда
        bike.status = BikeStatus.RENTED
        db.add(bike)

        # Создаем аренду
        rental = super().create(db, obj_in=obj_in)
        return rental

    def finish_rental(
            self,
            db: Session,
            *,
            rental_id: int,
            end_location_id: Optional[int] = None
    ) -> Rental:
        rental = self.get(db, id=rental_id)
        if not rental:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Rental not found"
            )

        if rental.end_time:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Rental already finished"
            )

        # Завершаем аренду
        rental.end_time = datetime.utcnow()
        if end_location_id:
            rental.end_location_id = end_location_id

        # Рассчитываем стоимость (пример)
        hours = (rental.end_time - rental.start_time).total_seconds() / 3600
        rental.total_price = round(hours * rental.price_per_hour, 2)

        # Обновляем статус велосипеда
        bike = db.query(Bike).filter(Bike.id == rental.bike_id).first()
        bike.status = BikeStatus.AVAILABLE

        db.add(rental)
        db.add(bike)
        db.commit()
        db.refresh(rental)

        return rental

    def get_user_rentals(
            self,
            db: Session,
            *,
            user_id: int,
            skip: int = 0,
            limit: int = 100,
            active_only: bool = False
    ) -> List[Rental]:
        query = db.query(self.model).filter(Rental.user_id == user_id)

        if active_only:
            query = query.filter(Rental.end_time.is_(None))

        return query.offset(skip).limit(limit).all()


rental_crud = CRUDRental(Rental)