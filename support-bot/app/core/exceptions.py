"""Ошибки инфраструктуры бота."""

class UnsupportedDatabaseError(ValueError):
    """В DATABASE_URL указана не PostgreSQL."""
