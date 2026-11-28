"""Ошибки бизнес-логики подборок."""


class UnknownProductError(ValueError):
    """В состав подборки передан товар, которого нет."""


class CollectionNotFoundError(LookupError):
    """Подборка отсутствует."""
