"""Точка входа API: приложение FastAPI, роутеры, обработчики ошибок и почтовый обработчик."""

import asyncio
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Annotated

from fastapi import Depends, FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from app.admin import routes as admin_auth
from app.cart import routes as cart
from app.catalog import admin_routes as admin_catalog
from app.catalog import routes as catalog
from app.collections import admin_routes as admin_collections
from app.collections import routes as collections
from app.contacts import admin_routes as admin_contacts
from app.contacts import routes as contacts
from app.core.config import MEDIA_URL, get_settings
from app.core.error_handlers import register_error_handlers
from app.core.mail_worker import run_mail_queues
from app.core.schemas import HealthOut
from app.core.usecases.get_health import GetHealthUseCase
from app.delivery import routes as delivery
from app.delivery.auth import CdekAuth
from app.documents import admin_routes as admin_documents
from app.documents import routes as documents
from app.favorites import routes as favorites
from app.feedback import admin_routes as admin_feedback
from app.feedback import routes as feedback
from app.landing import admin_routes as admin_landing
from app.landing import routes as landing
from app.orders import admin_routes as admin_orders
from app.orders import routes as orders
from app.stock_notifications import routes as stock_notifications
from app.users import admin_routes as admin_users
from app.users import routes as users

settings = get_settings()


@asynccontextmanager
async def lifespan(application: FastAPI) -> AsyncIterator[None]:
    """Запустить почтовые очереди и завершить текущие отправки при остановке API."""

    stop = asyncio.Event()
    worker = asyncio.create_task(run_mail_queues(stop))

    try:
        yield
    finally:
        stop.set()
        await worker


app = FastAPI(
    lifespan=lifespan if settings.smtp_host else None,
    title="COUNTUR API",
    version="0.1.0",
    docs_url="/api/docs",
    openapi_url="/api/openapi.json",
)

app.state.cdek_auth = CdekAuth(settings.cdek_account, settings.cdek_password)
register_error_handlers(app)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/api/health", tags=["service"])
async def health(usecase: Annotated[GetHealthUseCase, Depends()]) -> HealthOut:
    """Подтвердить доступность API."""

    return usecase.execute()


app.include_router(catalog.router, prefix="/api/v1")
app.include_router(collections.router, prefix="/api/v1")
app.include_router(delivery.router, prefix="/api/v1")
app.include_router(cart.router, prefix="/api/v1")
app.include_router(favorites.router, prefix="/api/v1")
app.include_router(stock_notifications.router, prefix="/api/v1")
app.include_router(orders.router, prefix="/api/v1")
app.include_router(landing.router, prefix="/api/v1")
app.include_router(contacts.router, prefix="/api/v1")
app.include_router(feedback.router, prefix="/api/v1")
app.include_router(documents.router, prefix="/api/v1")
app.include_router(users.router, prefix="/api/v1")
app.include_router(admin_auth.router, prefix="/api/v1")
app.include_router(admin_catalog.router, prefix="/api/v1")
app.include_router(admin_collections.router, prefix="/api/v1")
app.include_router(admin_orders.router, prefix="/api/v1")
app.include_router(admin_landing.router, prefix="/api/v1")
app.include_router(admin_contacts.router, prefix="/api/v1")
app.include_router(admin_feedback.router, prefix="/api/v1")
app.include_router(admin_documents.router, prefix="/api/v1")
app.include_router(admin_users.router, prefix="/api/v1")

Path(settings.media_dir).mkdir(parents=True, exist_ok=True)
app.mount(MEDIA_URL, StaticFiles(directory=settings.media_dir), name="media")
