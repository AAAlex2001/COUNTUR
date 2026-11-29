"""Проверки редактирования контактов и публикации геолокации."""

import asyncio
from unittest.mock import AsyncMock

import pytest

from app.contacts.admin_schemas import AdminContactsUpdateIn
from app.contacts.models import ContactsSettings
from app.contacts.schemas import ContactsOut
from app.contacts.usecases.admin.update_contacts import UpdateContactsUseCase
from app.contacts.usecases.get_store_contacts import GetStoreContactsUseCase


@pytest.fixture
def fields() -> AdminContactsUpdateIn:
    values = {
        name: True if field.annotation is bool else name
        for name, field in ContactsOut.model_fields.items()
    }
    values.update(
        email="store@example.com",
        operator_email="operator@example.com",
        map_url="https://example.com/map",
    )
    return AdminContactsUpdateIn.model_validate(values)


def test_editor_saves_every_section(fields):
    repository = AsyncMock()
    repository.get.return_value = ContactsSettings(**fields.model_dump())

    saved = asyncio.run(UpdateContactsUseCase(repository).execute(fields))

    repository.update.assert_awaited_once_with(fields.model_dump())
    assert saved.model_dump() == fields.model_dump()


@pytest.mark.parametrize(
    ("location", "map_visible", "expected_address", "expected_map"),
    [
        (False, True, "", ""),
        (True, False, "store_address", ""),
        (True, True, "store_address", "https://example.com/map"),
    ],
)
def test_visibility_only_affects_public_copy(
    fields, location, map_visible, expected_address, expected_map
):
    fields.show_location = location
    fields.show_map = map_visible
    settings = ContactsSettings(**fields.model_dump())
    repository = AsyncMock()
    repository.get.return_value = settings
    public = asyncio.run(GetStoreContactsUseCase(repository).execute())

    assert public.store_address == expected_address
    assert public.map_url == expected_map
    assert ContactsOut.model_validate(settings).model_dump() == fields.model_dump()
