from app.users.admin_repo import AdminUserRepository
from app.users.admin_schemas import UserAdminListSchema
from app.users.schemas import UserSchema


class ListUsersUseCase:
    """Показать покупателей."""

    def __init__(self, users: AdminUserRepository) -> None:
        """Подключить покупателей."""

        self.users = users

    async def execute(self, q: str | None, limit: int, offset: int) -> UserAdminListSchema:
        """Показать покупателей."""

        search = q.strip() if q else None
        items = await self.users.list_users(search, limit, offset)
        total = await self.users.count_users(search)

        return UserAdminListSchema(
            users=[UserSchema.model_validate(item) for item in items], total=total
        )
