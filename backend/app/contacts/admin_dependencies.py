"""Сборка сценариев контактов для админки."""

from app.contacts.admin_repo import AdminContactsSettingsRepository
from app.contacts.usecases.admin.get_contacts_settings import GetContactsSettingsUseCase
from app.contacts.usecases.admin.update_contacts import UpdateContactsUseCase
from app.core.database import DatabaseSession


def get_contacts_usecase(db: DatabaseSession) -> GetContactsSettingsUseCase:
    """Открыть настройки контактов."""

    return GetContactsSettingsUseCase(contacts=AdminContactsSettingsRepository(db))


def get_update_contacts_usecase(db: DatabaseSession) -> UpdateContactsUseCase:
    """Подготовить обновление контактов."""

    return UpdateContactsUseCase(contacts=AdminContactsSettingsRepository(db))
