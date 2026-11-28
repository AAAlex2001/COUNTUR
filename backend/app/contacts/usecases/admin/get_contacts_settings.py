from app.contacts.admin_repo import AdminContactsSettingsRepository
from app.contacts.schemas import ContactsSettingsSchema


class GetContactsSettingsUseCase:
    """Открыть настройки контактов."""

    def __init__(self, contacts: AdminContactsSettingsRepository) -> None:
        """Подключить настройки контактов."""

        self.contacts = contacts

    async def execute(self) -> ContactsSettingsSchema:
        """Открыть настройки контактов."""

        settings = await self.contacts.get()
        return ContactsSettingsSchema.model_validate(settings)
