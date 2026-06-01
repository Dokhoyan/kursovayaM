from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.openapi.docs import get_redoc_html
from sqlalchemy import text

from lib.handlers.v1.router import api_router
from lib.core.config import settings
from lib.infra.db.base import Base
from lib.infra.db.session import SessionLocal, engine
from lib.domain.models import Category, Order, OrderItem, Product


@asynccontextmanager
async def lifespan(_: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title=settings.app_name,
    description=settings.app_description,
    version=settings.app_version,
    contact={"name": "TechnoMarket API Team"},
    license_info={"name": "MIT"},
    openapi_tags=[
        {"name": "Health", "description": "Сервисные проверки состояния приложения и БД."},
        {"name": "Categories", "description": "CRUD для товарных категорий."},
        {"name": "Products", "description": "CRUD для товаров интернет-магазина."},
        {"name": "Orders", "description": "Операции с заказами и статусами заказов."},
    ],
    servers=[
        {"url": "http://localhost:8000", "description": "Local development"},
    ],
    redoc_url=None,
    lifespan=lifespan,
)


app.include_router(api_router, prefix=settings.api_v1_prefix)


@app.get("/livez", tags=["Health"], summary="Liveness probe")
def live_check() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/readyz", tags=["Health"], summary="Readiness probe")
def ready_check() -> dict[str, str]:
    with SessionLocal() as session:
        session.execute(text("SELECT 1"))
    return {"status": "ready"}


@app.get("/redoc", include_in_schema=False)
def redoc_documentation() -> object:
    return get_redoc_html(
        openapi_url=app.openapi_url,
        title=f"{app.title} - ReDoc",
        redoc_js_url="https://cdn.jsdelivr.net/npm/redoc@2.5.2/bundles/redoc.standalone.js",
        with_google_fonts=False,
    )
