from app.users.models import User
from app.users.schemas import UserSchema


class GetProfileUseCase:
    """Профиль авторизованного покупателя."""

    def execute(self, user: User) -> UserSchema:
        """Показать покупателю его профиль."""

        return UserSchema.model_validate(user)
