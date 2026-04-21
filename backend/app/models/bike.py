from sqlalchemy import Column, Integer, String, Boolean, ForeignKey, DateTime, Enum
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.db.base import Base
import enum


class BikeStatus(enum.Enum):
    AVAILABLE = "available"
    RENTED = "rented"
    REPAIR = "repair"
    MAINTENANCE = "maintenance"


class Bike(Base):
    __tablename__ = "bikes"

    id = Column(Integer, primary_key=True, index=True)
    model = Column(String, index=True, nullable=False)
    type = Column(String, nullable=True)
    status = Column(Enum(BikeStatus), default=BikeStatus.AVAILABLE)
    is_active = Column(Boolean, default=True)

    location_id = Column(Integer, ForeignKey("locations.id"), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    location = relationship("Location", back_populates="bikes")
    rentals = relationship("Rental", back_populates="bike", cascade="all, delete-orphan")
    repairs = relationship("Repair", back_populates="bike", cascade="all, delete-orphan")