"""HTTP-маршрут контактов для сайта."""

from typing import Annotated

from fastapi import APIRouter, Depends

from app.contacts.dependencies import get_store_contacts_usecase
from app.contacts.schemas import ContactsOut
from app.contacts.usecases.get_store_contacts import GetStoreContactsUseCase

router = APIRouter(prefix="/contacts", tags=["contacts"])


@router.get("")
async def get_contacts(
    usecase: Annotated[GetStoreContactsUseCase, Depends(get_store_contacts_usecase)],
) -> ContactsOut:
    """Показать контакты магазина."""

    return await usecase.execute()
