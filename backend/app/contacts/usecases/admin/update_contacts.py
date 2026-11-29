"""Сценарий сохранения контактов."""

from app.contacts.admin_repo import AdminContactsSettingsRepository
from app.contacts.admin_schemas import AdminContactsUpdateIn
from app.contacts.schemas import ContactsOut


class UpdateContactsUseCase:
    """Сохранить настройки контактов."""

    def __init__(self, contacts: AdminContactsSettingsRepository) -> None:
        """Подключить настройки контактов."""

        self.contacts = contacts

    async def execute(self, payload: AdminContactsUpdateIn) -> ContactsOut:
        """Сохранить страницу контактов: форма заменяет все поля."""

        await self.contacts.update(payload.model_dump())
        settings = await self.contacts.get()

        return ContactsOut.from_settings(settings)
