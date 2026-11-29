"""Схемы ответов о покупателях для панели управления."""

from pydantic import BaseModel, Field

from app.users.models import User
from app.users.schemas import UserOut


class AdminUserListOut(BaseModel):
    """Страница списка покупателей в админке."""

    users: list[UserOut]
    total: int = Field(..., description="Сколько покупателей подходит под поиск")

    @classmethod
    def from_users(cls, users: list[User], total: int) -> "AdminUserListOut":
        """Собрать страницу покупателей."""

        return cls(users=[UserOut.from_user(user) for user in users], total=total)
