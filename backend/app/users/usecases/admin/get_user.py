"""Сценарий карточки покупателя в админке."""

from app.users.admin_repo import AdminUserRepository
from app.users.exceptions import UserNotFoundError
from app.users.schemas import UserOut


class GetUserUseCase:
    """Показать покупателя."""

    def __init__(self, users: AdminUserRepository) -> None:
        """Подключить покупателей."""

        self.users = users

    async def execute(self, user_id: int) -> UserOut:
        """Показать покупателя."""

        user = await self.users.get_by_id(user_id)
        if user is None:
            raise UserNotFoundError(user_id)

        return UserOut.from_user(user)
