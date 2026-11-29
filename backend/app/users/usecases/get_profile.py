"""Сценарий профиля текущего покупателя."""

from app.users.models import User
from app.users.schemas import UserOut


class GetProfileUseCase:
    """Профиль авторизованного покупателя."""

    def execute(self, user: User) -> UserOut:
        """Показать покупателю его профиль."""

        return UserOut.from_user(user)
