from collections.abc import Iterator
from itertools import count

from slugify import slugify
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

SLUG_PATTERN = r"^[a-z0-9]+(?:-[a-z0-9]+)*$"


def make_slug(text: str) -> str:
    """Составить адрес из названия."""

    return slugify(text) or "item"


def slug_candidates(wanted: str, limit: int) -> Iterator[str]:
    """Предложить свободные варианты адреса."""

    yield wanted[:limit]

    for number in count(2):
        suffix = f"-{number}"
        yield wanted[: limit - len(suffix)] + suffix


def violates_constraint(error: IntegrityError, constraint: str) -> bool:
    """Распознать конфликт записи."""

    return getattr(error.orig.__cause__, "constraint_name", None) == constraint


async def save_slug(db: AsyncSession, record, wanted: str) -> None:
    """Сохранить уникальный адрес."""

    column = record.__table__.c.slug
    constraint = f"{record.__tablename__}_slug_key"

    for slug in slug_candidates(wanted, column.type.length):
        try:
            async with db.begin_nested():
                record.slug = slug
                db.add(record)
                await db.flush()
            return
        except IntegrityError as error:
            if not violates_constraint(error, constraint):
                raise
