from pydantic import BaseModel, Field

from app.users.schemas import UserSchema


class UserAdminListSchema(BaseModel):
    """Страница списка покупателей в админке."""

    users: list[UserSchema]
    total: int = Field(..., description="Сколько покупателей подходит под поиск")
