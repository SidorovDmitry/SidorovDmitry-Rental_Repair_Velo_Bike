from sqlalchemy.orm import Session
from app.crud import rental_crud, bike_crud
from app.schemas.rental import RentalCreate
from app.models.user import User


class RentalService:
    def __init__(self, db: Session):
        self.db = db

    def start_rental(self, user: User, bike_id: int, location_id: int):
        """Начать аренду велосипеда"""
        rental_in = RentalCreate(
            user_id=user.id,
            bike_id=bike_id,
            start_location_id=location_id
        )
        return rental_crud.create_with_check(self.db, obj_in=rental_in)

    def finish_rental(self, rental_id: int, end_location_id: int = None):
        """Завершить аренду"""
        return rental_crud.finish_rental(
            self.db,
            rental_id=rental_id,
            end_location_id=end_location_id
        )

    def get_user_active_rentals(self, user_id: int):
        """Получить активные аренды пользователя"""
        return rental_crud.get_user_rentals(
            self.db,
            user_id=user_id,
            active_only=True
        )