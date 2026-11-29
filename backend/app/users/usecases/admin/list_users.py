"""Сценарий списка покупателей в админке."""

from app.users.admin_repo import AdminUserRepository
from app.users.admin_schemas import AdminUserListOut


class ListUsersUseCase:
    """Показать покупателей."""

    def __init__(self, users: AdminUserRepository) -> None:
        """Подключить покупателей."""

        self.users = users

    async def execute(self, search: str | None, limit: int, offset: int) -> AdminUserListOut:
        """Показать страницу покупателей с поиском по имени и email."""

        if search is not None:
            search = search.strip()

        users = await self.users.list_users(search, limit, offset)
        total = await self.users.count_users(search)

        return AdminUserListOut.from_users(users, total)
