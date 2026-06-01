from fastapi import APIRouter

from lib.handlers.v1.categories import router as categories_router
from lib.handlers.v1.orders import router as orders_router
from lib.handlers.v1.products import router as products_router

api_router = APIRouter()
api_router.include_router(categories_router)
api_router.include_router(products_router)
api_router.include_router(orders_router)
