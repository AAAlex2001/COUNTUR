"""Схемы входа администратора."""

from pydantic import BaseModel, Field


class AdminLoginIn(BaseModel):
    """Данные для входа в административную панель."""

    login: str = Field(..., min_length=1, max_length=64, description="Логин")
    password: str = Field(..., min_length=1, max_length=128, description="Пароль")


class AdminOut(BaseModel):
    """Администратор, под которым выполнен вход."""

    login: str = Field(..., description="Логин")

    @classmethod
    def from_login(cls, login: str) -> "AdminOut":
        """Собрать ответ по логину администратора."""

        return cls(login=login)
