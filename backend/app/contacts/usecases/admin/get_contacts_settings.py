"""Сценарий открытия настроек контактов."""

from app.contacts.admin_repo import AdminContactsSettingsRepository
from app.contacts.schemas import ContactsOut


class GetContactsSettingsUseCase:
    """Открыть настройки контактов."""

    def __init__(self, contacts: AdminContactsSettingsRepository) -> None:
        """Подключить настройки контактов."""

        self.contacts = contacts

    async def execute(self) -> ContactsOut:
        """Открыть настройки контактов целиком, вместе со скрытыми блоками."""

        settings = await self.contacts.get()

        return ContactsOut.from_settings(settings)
