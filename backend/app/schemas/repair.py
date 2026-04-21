from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class RepairBase(BaseModel):
    bike_id: int
    description: str
    cost: Optional[float] = None


class RepairCreate(RepairBase):
    pass


class RepairUpdate(BaseModel):
    description: Optional[str] = None
    cost: Optional[float] = None
    completed_at: Optional[datetime] = None


class RepairOut(RepairBase):
    id: int
    created_at: datetime
    completed_at: Optional[datetime] = None

    class Config:
        from_attributes = True
