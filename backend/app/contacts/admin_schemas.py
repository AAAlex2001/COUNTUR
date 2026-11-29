"""Схемы контактов для админки."""

from pydantic import HttpUrl, field_validator, validate_email

from app.contacts.schemas import ContactFields


class AdminContactsUpdateIn(ContactFields):
    """Данные формы редактирования контактов."""

    @field_validator("email", "operator_email")
    @classmethod
    def validate_contact_email(cls, address: str) -> str:
        """Проверить контактный email."""

        if not address:
            return address

        _, email = validate_email(address)
        return email

    @field_validator("map_url")
    @classmethod
    def validate_map_url(cls, address: str) -> str:
        """Проверить ссылку на карту."""

        if not address:
            return address

        return str(HttpUrl(address))
