from fastapi import APIRouter, Query, status
from sqlalchemy.exc import IntegrityError

from lib.handlers.dependencies import DBSession
from lib.handlers.errors import conflict, not_found
from lib.repositories.category import category_crud
from lib.domain.schemas.category import CategoryCreate, CategoryRead, CategoryUpdate
from lib.domain.schemas.common import ErrorResponse

router = APIRouter(prefix="/categories", tags=["Categories"])


@router.post(
    "/",
    response_model=CategoryRead,
    status_code=status.HTTP_201_CREATED,
    summary="Create category",
    responses={409: {"model": ErrorResponse, "description": "Category already exists"}},
)
def create_category(payload: CategoryCreate, db: DBSession):
    try:
        return category_crud.create(db, payload)
    except IntegrityError:
        db.rollback()
        raise conflict("Category already exists")


@router.get("/", response_model=list[CategoryRead], summary="List categories")
def list_categories(
    db: DBSession,
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=200),
):
    return category_crud.list(db, skip=skip, limit=limit)


@router.get(
    "/{category_id}",
    response_model=CategoryRead,
    summary="Get category by id",
    responses={404: {"model": ErrorResponse, "description": "Category not found"}},
)
def get_category(category_id: int, db: DBSession):
    category = category_crud.get(db, category_id)
    if not category:
        raise not_found("Category")
    return category


@router.put(
    "/{category_id}",
    response_model=CategoryRead,
    summary="Update category",
    responses={
        404: {"model": ErrorResponse, "description": "Category not found"},
        409: {"model": ErrorResponse, "description": "Category name conflict"},
    },
)
def update_category(category_id: int, payload: CategoryUpdate, db: DBSession):
    category = category_crud.get(db, category_id)
    if not category:
        raise not_found("Category")
    try:
        return category_crud.update(db, category, payload)
    except IntegrityError:
        db.rollback()
        raise conflict("Category name must be unique")


@router.delete(
    "/{category_id}",
    response_model=CategoryRead,
    summary="Delete category",
    responses={404: {"model": ErrorResponse, "description": "Category not found"}},
)
def delete_category(category_id: int, db: DBSession):
    category = category_crud.delete(db, category_id)
    if not category:
        raise not_found("Category")
    return category
