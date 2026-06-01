from fastapi import APIRouter, Query, status
from sqlalchemy.exc import IntegrityError

from lib.handlers.dependencies import DBSession
from lib.handlers.errors import conflict, not_found
from lib.repositories.category import category_crud
from lib.repositories.product import product_crud
from lib.domain.schemas.common import ErrorResponse
from lib.domain.schemas.product import ProductCreate, ProductRead, ProductUpdate

router = APIRouter(prefix="/products", tags=["Products"])


@router.post(
    "/",
    response_model=ProductRead,
    status_code=status.HTTP_201_CREATED,
    summary="Create product",
    responses={
        404: {"model": ErrorResponse, "description": "Category not found"},
        409: {"model": ErrorResponse, "description": "Product already exists"},
    },
)
def create_product(payload: ProductCreate, db: DBSession):
    if not category_crud.get(db, payload.category_id):
        raise not_found("Category")
    try:
        return product_crud.create(db, payload)
    except IntegrityError:
        db.rollback()
        raise conflict("Product already exists")


@router.get("/", response_model=list[ProductRead], summary="List products")
def list_products(
    db: DBSession,
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=200),
):
    return product_crud.list(db, skip=skip, limit=limit)


@router.get(
    "/{product_id}",
    response_model=ProductRead,
    summary="Get product by id",
    responses={404: {"model": ErrorResponse, "description": "Product not found"}},
)
def get_product(product_id: int, db: DBSession):
    product = product_crud.get(db, product_id)
    if not product:
        raise not_found("Product")
    return product


@router.put(
    "/{product_id}",
    response_model=ProductRead,
    summary="Update product",
    responses={
        404: {"model": ErrorResponse, "description": "Product or category not found"},
        409: {"model": ErrorResponse, "description": "Product name conflict"},
    },
)
def update_product(product_id: int, payload: ProductUpdate, db: DBSession):
    product = product_crud.get(db, product_id)
    if not product:
        raise not_found("Product")

    if payload.category_id and not category_crud.get(db, payload.category_id):
        raise not_found("Category")

    try:
        return product_crud.update(db, product, payload)
    except IntegrityError:
        db.rollback()
        raise conflict("Product name must be unique")


@router.delete(
    "/{product_id}",
    response_model=ProductRead,
    summary="Delete product",
    responses={404: {"model": ErrorResponse, "description": "Product not found"}},
)
def delete_product(product_id: int, db: DBSession):
    product = product_crud.delete(db, product_id)
    if not product:
        raise not_found("Product")
    return product
