"""Сборка сценария контактов для сайта."""

from app.contacts.repo import ContactsSettingsRepository
from app.contacts.usecases.get_store_contacts import GetStoreContactsUseCase
from app.core.database import DatabaseSession


def get_store_contacts_usecase(db: DatabaseSession) -> GetStoreContactsUseCase:
    """Подготовить контакты витрины."""

    return GetStoreContactsUseCase(contacts=ContactsSettingsRepository(db))
