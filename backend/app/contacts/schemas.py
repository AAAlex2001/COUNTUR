from pydantic import ConfigDict

from app.contacts.fields import ContactFields


class ContactsSettingsSchema(ContactFields):
    """Контакты магазина и оператора."""

    model_config = ConfigDict(from_attributes=True)
