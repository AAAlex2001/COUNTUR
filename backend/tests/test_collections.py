"""Проверки состава подборки в админке."""

import asyncio
from unittest.mock import AsyncMock

import pytest

from app.collections.admin_schemas import AdminCollectionCreateIn, AdminCollectionUpdateIn
from app.collections.exceptions import UnknownProductError
from app.collections.models import Collection
from app.collections.usecases.admin.create_collection import CreateCollectionUseCase
from app.collections.usecases.admin.update_collection import UpdateCollectionUseCase


def test_create_rejects_unknown_product() -> None:
    collections = AsyncMock()
    products = AsyncMock()
    products.list_by_ids.return_value = []
    payload = AdminCollectionCreateIn(title="Новинки", product_ids=[7])

    with pytest.raises(UnknownProductError):
        asyncio.run(CreateCollectionUseCase(collections, products).execute(payload))

    collections.add.assert_not_awaited()


def test_update_checks_each_product_once() -> None:
    collections = AsyncMock()
    collections.lock_by_id.return_value = Collection(id=1, products=[])
    products = AsyncMock()
    products.list_by_ids.return_value = []
    payload = AdminCollectionUpdateIn(product_ids=[5, 5])

    with pytest.raises(UnknownProductError):
        asyncio.run(UpdateCollectionUseCase(collections, products).execute(1, payload))

    products.list_by_ids.assert_awaited_once_with([5])
    collections.save.assert_not_awaited()
