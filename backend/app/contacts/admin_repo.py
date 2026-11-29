"""Запросы к настройкам контактов для админки."""

from sqlalchemy import select, update
from sqlalchemy.ext.asyncio import AsyncSession

from app.contacts.models import ContactsSettings

CONTACTS_SETTINGS_ID = 1


class AdminContactsSettingsRepository:
    """Настройки контактов магазина."""

    def __init__(self, db: AsyncSession) -> None:
        """Подключить сессию базы."""

        self.db = db

    async def get(self) -> ContactsSettings:
        """Получить контакты магазина."""

        query = select(ContactsSettings).where(ContactsSettings.id == CONTACTS_SETTINGS_ID)
        result = await self.db.execute(query)
        return result.scalar_one()

    async def update(self, values: dict[str, str | bool]) -> None:
        """Записать все поля контактов магазина."""

        query = (
            update(ContactsSettings)
            .where(ContactsSettings.id == CONTACTS_SETTINGS_ID)
            .values(values)
        )
        await self.db.execute(query)
        await self.db.commit()
