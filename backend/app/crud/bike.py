from app.crud.base import CRUDBase
from app.models.bike import Bike
from app.schemas.bike import BikeCreate, BikeUpdate

bike_crud = CRUDBase[Bike, BikeCreate, BikeUpdate](Bike)
