# app/schemas/bike.py
from pydantic import BaseModel, ConfigDict
from typing import Optional
from app.models.bike import BikeStatus


class BikeBase(BaseModel):
    model: str
    type: Optional[str] = None
    location_id: Optional[int] = None
    status: BikeStatus = BikeStatus.AVAILABLE


class BikeCreate(BikeBase):
    pass


class BikeUpdate(BaseModel):
    model: Optional[str] = None
    type: Optional[str] = None
    location_id: Optional[int] = None
    status: Optional[BikeStatus] = None
    is_active: Optional[bool] = None


class BikeOut(BikeBase):
    id: int
    is_active: bool
    status: BikeStatus

    model_config = ConfigDict(from_attributes=True)