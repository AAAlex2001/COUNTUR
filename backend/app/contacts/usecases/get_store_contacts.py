"""Сценарий контактов для сайта."""

from app.contacts.repo import ContactsSettingsRepository
from app.contacts.schemas import ContactsOut


class GetStoreContactsUseCase:
    """Контакты витрины."""

    def __init__(self, contacts: ContactsSettingsRepository) -> None:
        """Подключить настройки контактов."""

        self.contacts = contacts

    async def execute(self) -> ContactsOut:
        """Контакты для сайта: поля скрытых блоков пустые, в базе они сохраняются."""

        settings = await self.contacts.get()
        contacts = ContactsOut.from_settings(settings)

        if not contacts.show_location:
            contacts.location_title = ""
            contacts.store_address = ""
            contacts.hours = ""
            contacts.directions = ""
            contacts.map_url = ""

        if not contacts.show_map:
            contacts.map_url = ""

        return contacts
