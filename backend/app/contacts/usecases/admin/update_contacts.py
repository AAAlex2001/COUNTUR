from app.contacts.admin_repo import AdminContactsSettingsRepository
from app.contacts.admin_schemas import UpdateContactsSchema
from app.contacts.schemas import ContactsSettingsSchema


class UpdateContactsUseCase:
    """Настройки контактов."""

    def __init__(self, contacts: AdminContactsSettingsRepository) -> None:
        self.contacts = contacts

    async def execute(self, payload: UpdateContactsSchema) -> ContactsSettingsSchema:
        """Сохранить страницу контактов."""

        settings = await self.contacts.get()

        for field, value in payload.model_dump().items():
            setattr(settings, field, value)

        settings = await self.contacts.save(settings)

        return ContactsSettingsSchema.model_validate(settings)
