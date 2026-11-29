"""Адреса (slug) для товаров, категорий, брендов и подборок."""

from asyncpg.exceptions import IntegrityConstraintViolationError
from slugify import slugify
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.base import Base

SLUG_PATTERN = r"^[a-z0-9]+(?:-[a-z0-9]+)*$"
LONGEST_SUFFIX = len("-99999")


def make_slug(text: str) -> str:
    """Составить адрес из названия; из пустого получится "item"."""

    slug = slugify(text)
    if not slug:
        return "item"

    return slug


def numbered_slug(wanted: str, limit: int, number: int) -> str:
    """Адрес с номером, обрезанный до limit символов: 1 — без суффикса, дальше -2, -3 и т. д."""

    suffix = "" if number == 1 else f"-{number}"
    prefix = wanted[: limit - len(suffix)].rstrip("-")

    return prefix + suffix


def violates_constraint(error: IntegrityError, constraint: str) -> bool:
    """Проверить, что запись в БД нарушила именно ограничение constraint."""

    cause = error.orig.__cause__
    if not isinstance(cause, IntegrityConstraintViolationError):
        return False

    return cause.constraint_name == constraint


async def free_slug(db: AsyncSession, record: Base, wanted: str) -> str:
    """Подобрать записи свободный адрес: wanted, а если занят — wanted-2, wanted-3 и далее."""

    model = type(record)
    limit = model.__table__.c.slug.type.length
    common_prefix = wanted[: limit - LONGEST_SUFFIX]
    query = select(model.slug).where(model.slug.startswith(common_prefix), model.id != record.id)
    taken = set(await db.scalars(query))

    number = 1
    while numbered_slug(wanted, limit, number) in taken:
        number += 1

    return numbered_slug(wanted, limit, number)
