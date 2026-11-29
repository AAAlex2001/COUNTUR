"""HTTP-маршруты контактов в админке."""

from typing import Annotated

from fastapi import APIRouter, Depends

from app.admin.dependencies import require_admin
from app.contacts.admin_dependencies import get_contacts_usecase, get_update_contacts_usecase
from app.contacts.admin_schemas import AdminContactsUpdateIn
from app.contacts.schemas import ContactsOut
from app.contacts.usecases.admin.get_contacts_settings import GetContactsSettingsUseCase
from app.contacts.usecases.admin.update_contacts import UpdateContactsUseCase

router = APIRouter(
    prefix="/admin/contacts",
    tags=["admin: contacts"],
    dependencies=[Depends(require_admin)],
)


@router.get("")
async def get_contacts(
    usecase: Annotated[GetContactsSettingsUseCase, Depends(get_contacts_usecase)],
) -> ContactsOut:
    """Открыть настройки контактов."""

    return await usecase.execute()


@router.put("")
async def update_contacts(
    payload: AdminContactsUpdateIn,
    usecase: Annotated[UpdateContactsUseCase, Depends(get_update_contacts_usecase)],
) -> ContactsOut:
    """Сохранить настройки контактов."""

    return await usecase.execute(payload)
