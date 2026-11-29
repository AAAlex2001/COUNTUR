"""Схемы служебных ответов API."""

from pydantic import BaseModel


class HealthOut(BaseModel):
    """Ответ проверки доступности."""

    status: str

    @classmethod
    def from_status(cls, status: str) -> "HealthOut":
        """Собрать ответ проверки доступности."""

        return cls(status=status)
