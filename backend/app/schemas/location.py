# app/schemas/location.py
from pydantic import BaseModel
from typing import Optional


class LocationBase(BaseModel):
    name: str
    address: str
    latitude: float
    longitude: float


class LocationCreate(LocationBase):
    pass


class LocationUpdate(BaseModel):
    name: Optional[str] = None
    address: Optional[str] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None


class LocationOut(LocationBase):
    id: int

    class Config:
        from_attributes = True