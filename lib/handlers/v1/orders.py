from fastapi import APIRouter, HTTPException, Query, status
from sqlalchemy.orm import Session, joinedload

from lib.handlers.dependencies import DBSession
from lib.handlers.errors import not_found
from lib.repositories.order import order_crud
from lib.domain.models.order import Order
from lib.domain.models.product import Product
from lib.domain.schemas.common import ErrorResponse
from lib.domain.schemas.order import OrderCreate, OrderRead, OrderUpdateStatus
from lib.service.order import OrderService

router = APIRouter(prefix="/orders", tags=["Orders"])


def _get_order_with_items(db: Session, order_id: int) -> Order | None:
    return (
        db.query(Order)
        .options(joinedload(Order.items))
        .filter(Order.id == order_id)
        .first()
    )


@router.post(
    "/",
    response_model=OrderRead,
    status_code=status.HTTP_201_CREATED,
    summary="Create order",
    responses={
        400: {"model": ErrorResponse, "description": "Insufficient stock"},
        404: {"model": ErrorResponse, "description": "Product not found"},
    },
)
def create_order(payload: OrderCreate, db: DBSession):
    try:
        order = OrderService.create_order(db, payload)
        return _get_order_with_items(db, order.id)
    except HTTPException:
        db.rollback()
        raise


@router.get("/", response_model=list[OrderRead], summary="List orders")
def list_orders(
    db: DBSession,
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=200),
):
    return db.query(Order).options(joinedload(Order.items)).offset(skip).limit(limit).all()


@router.get(
    "/{order_id}",
    response_model=OrderRead,
    summary="Get order by id",
    responses={404: {"model": ErrorResponse, "description": "Order not found"}},
)
def get_order(order_id: int, db: DBSession):
    order = _get_order_with_items(db, order_id)
    if not order:
        raise not_found("Order")
    return order


@router.patch(
    "/{order_id}/status",
    response_model=OrderRead,
    summary="Update order status",
    responses={404: {"model": ErrorResponse, "description": "Order not found"}},
)
def update_order_status(order_id: int, payload: OrderUpdateStatus, db: DBSession):
    order = order_crud.get(db, order_id)
    if not order:
        raise not_found("Order")

    updated = order_crud.update_status(db, order, payload.status)
    return _get_order_with_items(db, updated.id)


@router.delete(
    "/{order_id}",
    response_model=OrderRead,
    summary="Delete order",
    responses={404: {"model": ErrorResponse, "description": "Order not found"}},
)
def delete_order(order_id: int, db: DBSession):
    order = _get_order_with_items(db, order_id)
    if not order:
        raise not_found("Order")

    for item in order.items:
        product = db.get(Product, item.product_id)
        if product:
            product.stock += item.quantity
            db.add(product)

    db.delete(order)
    db.commit()
    return order
