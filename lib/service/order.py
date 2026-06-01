from decimal import Decimal

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from lib.core.constants import OrderStatus
from lib.domain.models.order import Order
from lib.domain.models.order_item import OrderItem
from lib.domain.models.product import Product
from lib.domain.schemas.order import OrderCreate


class OrderService:
    @staticmethod
    def create_order(db: Session, payload: OrderCreate) -> Order:
        order = Order(
            customer_email=str(payload.customer_email),
            status=OrderStatus.NEW,
            total_amount=Decimal("0"),
        )

        db.add(order)
        db.flush()

        total = Decimal("0")
        for item in payload.items:
            product = db.get(Product, item.product_id)
            if not product:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail=f"Product with id={item.product_id} not found",
                )
            if product.stock < item.quantity:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=f"Insufficient stock for product id={item.product_id}",
                )

            product.stock -= item.quantity
            line_total = product.price * item.quantity
            total += line_total

            order_item = OrderItem(
                order_id=order.id,
                product_id=product.id,
                quantity=item.quantity,
                unit_price=product.price,
            )
            db.add(order_item)

        order.total_amount = total
        db.add(order)
        db.commit()
        db.refresh(order)
        return order
