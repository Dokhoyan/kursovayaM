from sqlalchemy.orm import Session

from lib.core.constants import OrderStatus
from lib.repositories.base import CRUDBase
from lib.domain.models.order import Order


class CRUDOrder(CRUDBase[Order]):
    def update_status(self, db: Session, db_obj: Order, status: OrderStatus) -> Order:
        db_obj.status = status
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj


order_crud = CRUDOrder(Order)
