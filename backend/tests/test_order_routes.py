"""Тесты маршрутов заказов: доступ и разбор параметров запроса."""

import asyncio
from unittest.mock import AsyncMock

import httpx
import pytest
from fastapi import FastAPI

from app.admin.dependencies import require_admin
from app.core.error_handlers import register_error_handlers
from app.orders import admin_routes, routes
from app.orders.admin_dependencies import get_list_orders_usecase
from app.orders.admin_schemas import AdminOrderListOut
from app.orders.models import OrderStatus


@pytest.fixture
def app() -> FastAPI:
    """Подключить маршруты заказов и обработку ошибок."""

    application = FastAPI()
    application.include_router(routes.router)
    application.include_router(admin_routes.router)
    register_error_handlers(application)
    return application


async def get(app: FastAPI, path: str) -> httpx.Response:
    """Выполнить запрос в тестовое приложение."""

    transport = httpx.ASGITransport(app=app)
    async with httpx.AsyncClient(transport=transport, base_url="http://test") as client:
        return await client.get(path)


@pytest.mark.parametrize("path", ["/orders", "/admin/orders"])
def test_orders_require_login(app: FastAPI, path: str) -> None:
    response = asyncio.run(get(app, path))

    assert response.status_code == 401


def test_list_orders_passes_query_to_admin_usecase(app: FastAPI) -> None:
    usecase = AsyncMock()
    usecase.execute.return_value = AdminOrderListOut(orders=[], total=0)
    app.dependency_overrides[require_admin] = lambda: None
    app.dependency_overrides[get_list_orders_usecase] = lambda: usecase

    response = asyncio.run(get(app, "/admin/orders?status=shipped"))

    assert response.status_code == 200
    assert response.json() == {"orders": [], "total": 0}
    usecase.execute.assert_awaited_once_with(None, None, OrderStatus.SHIPPED, 50, 0)


def test_list_orders_rejects_invalid_limit(app: FastAPI) -> None:
    usecase = AsyncMock()
    app.dependency_overrides[require_admin] = lambda: None
    app.dependency_overrides[get_list_orders_usecase] = lambda: usecase

    response = asyncio.run(get(app, "/admin/orders?limit=201"))

    assert response.status_code == 422
    usecase.execute.assert_not_awaited()
