from slugify import slugify
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

SLUG_PATTERN = r"^[a-z0-9]+(?:-[a-z0-9]+)*$"


def make_slug(text: str) -> str:
    """Составить адрес из названия."""

    return slugify(text) or "item"


def numbered_slug(wanted: str, limit: int, number: int) -> str:
    """Первый адрес без номера, затем — с суффиксами -2, -3 и далее."""

    suffix = "" if number == 1 else f"-{number}"
    prefix = wanted[: limit - len(suffix)].rstrip("-")
    return prefix + suffix


def violates_constraint(error: IntegrityError, constraint: str) -> bool:
    """Распознать конфликт записи."""

    return getattr(error.orig.__cause__, "constraint_name", None) == constraint


async def save_slug(db: AsyncSession, record, wanted: str) -> None:
    """Сохранить уникальный адрес."""

    column = record.__table__.c.slug
    constraint = f"{record.__tablename__}_slug_key"

    number = 1
    while True:
        try:
            async with db.begin_nested():
                record.slug = numbered_slug(wanted, column.type.length, number)
                db.add(record)
                await db.flush()
            return
        except IntegrityError as error:
            if not violates_constraint(error, constraint):
                raise
            number += 1
