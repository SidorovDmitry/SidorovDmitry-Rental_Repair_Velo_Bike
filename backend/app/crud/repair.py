from app.crud.base import CRUDBase
from app.models.repair import Repair
from app.schemas.repair import RepairCreate, RepairUpdate

repair_crud = CRUDBase[Repair, RepairCreate, RepairUpdate](Repair)
