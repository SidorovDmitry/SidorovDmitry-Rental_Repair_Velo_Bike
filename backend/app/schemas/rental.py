# app/schemas/rental.py
from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class RentalBase(BaseModel):
    user_id: int
    bike_id: int
    start_location_id: Optional[int] = None


class RentalCreate(RentalBase):
    pass


class RentalUpdate(BaseModel):
    end_time: Optional[datetime] = None
    end_location_id: Optional[int] = None
    total_price: Optional[float] = None
    is_paid: Optional[bool] = None
    notes: Optional[str] = None


class RentalOut(RentalBase):
    id: int
    start_time: datetime
    end_time: Optional[datetime] = None
    end_location_id: Optional[int] = None
    price_per_hour: float
    total_price: Optional[float] = None
    is_paid: bool
    notes: Optional[str] = None

    class Config:
        from_attributes = True