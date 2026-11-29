"""Тесты регистрации и входа покупателя без БД."""

import asyncio
from datetime import UTC, datetime
from unittest.mock import AsyncMock

import pytest
from pydantic import ValidationError

from app.core.tokens import TokenRole
from app.users.exceptions import (
    EmailAlreadyTakenError,
    InvalidCredentialsError,
    InvalidCurrentPasswordError,
    WeakPasswordError,
)
from app.users.models import User
from app.users.passwords import verify_password
from app.users.schemas import PasswordChangeIn, UserLoginIn, UserOut, UserRegisterIn, UserUpdateIn
from app.users.usecases.change_password import ChangePasswordUseCase
from app.users.usecases.login_user import LoginUserUseCase
from app.users.usecases.register_user import RegisterUserUseCase
from app.users.usecases.update_profile import UpdateProfileUseCase

PASSWORD = "strong-pass-123"


class FakeUserRepository:
    """Покупатели в словаре по email."""

    def __init__(self) -> None:
        self.items: dict[str, User] = {}

    async def get_by_email(self, email: str) -> User | None:
        return self.items.get(email)

    async def add(self, user: User) -> User:
        return await self.save(user)

    async def save(self, user: User) -> User:
        if user.id is None:
            user.id = len(self.items) + 1
            user.created_at = datetime.now(UTC)
            user.notify_orders = True
            user.notify_promo = False
        self.items[user.email] = user

        return user

    async def replace_password(self, user: User, password_hash: str) -> bool:
        user.password_hash = password_hash
        return True


def register(
    users: FakeUserRepository, email: str = " Alex@Mail.ru ", password: str = PASSWORD
) -> UserOut:
    payload = UserRegisterIn(name=" Алексей ", email=email, password=password)

    sessions = AsyncMock()
    user, token = asyncio.run(RegisterUserUseCase(users, sessions).execute(payload))
    sessions.create.assert_awaited_once_with(token)
    assert isinstance(user, UserOut)
    return user


def test_register_normalizes_fields_and_hashes_password() -> None:
    users = FakeUserRepository()

    user = register(users)

    assert (user.name, user.email) == ("Алексей", "alex@mail.ru")
    assert "password_hash" not in user.model_dump()
    stored = users.items[user.email]
    assert stored.password_hash != PASSWORD
    assert stored.password_hash.startswith("$2")


def test_register_rejects_taken_email() -> None:
    users = FakeUserRepository()
    register(users)

    with pytest.raises(EmailAlreadyTakenError):
        register(users, email="ALEX@mail.ru")


def test_registration_requires_nonblank_name() -> None:
    with pytest.raises(ValidationError):
        UserRegisterIn(name="   ", email="alex@mail.ru", password=PASSWORD)


@pytest.mark.parametrize("field", ["email", "name", "notify_orders", "notify_promo"])
def test_profile_rejects_null_for_required_fields(field: str) -> None:
    with pytest.raises(ValidationError):
        UserUpdateIn.model_validate({field: None})


def test_profile_updates_only_supplied_fields() -> None:
    users = FakeUserRepository()
    profile = register(users)
    user = users.items[profile.email]
    user.phone = "123"
    user.address = "Москва"
    user.notify_orders = True

    changes = UserUpdateIn(phone=None, notify_orders=False)
    saved = asyncio.run(UpdateProfileUseCase(users).execute(user, changes))

    assert saved.name == "Алексей"
    assert saved.phone is None
    assert saved.address == "Москва"
    assert saved.notify_orders is False


@pytest.mark.parametrize("password", ["onlyletters", "1234567890", "я1" * 40])
def test_register_rejects_weak_password(password: str) -> None:
    with pytest.raises(WeakPasswordError):
        register(FakeUserRepository(), password=password)


def test_login_returns_user_for_valid_credentials() -> None:
    users = FakeUserRepository()
    register(users)

    sessions = AsyncMock()
    user, token = asyncio.run(
        LoginUserUseCase(users, sessions).execute(
            UserLoginIn(email="ALEX@mail.ru", password=PASSWORD)
        )
    )

    sessions.create.assert_awaited_once_with(token)
    assert user.email == "alex@mail.ru"


@pytest.mark.parametrize(
    ("email", "password"),
    [("alex@mail.ru", "wrong-pass-123"), ("nobody@mail.ru", PASSWORD)],
)
def test_login_rejects_wrong_email_or_password(email: str, password: str) -> None:
    users = FakeUserRepository()
    register(users)

    with pytest.raises(InvalidCredentialsError):
        asyncio.run(
            LoginUserUseCase(users, AsyncMock()).execute(
                UserLoginIn(email=email, password=password)
            )
        )


def test_change_password_replaces_hash_and_revokes_sessions() -> None:
    users = FakeUserRepository()
    profile = register(users)
    user = users.items[profile.email]
    sessions = AsyncMock()

    payload = PasswordChangeIn(current_password=PASSWORD, new_password="new-pass-456")
    asyncio.run(ChangePasswordUseCase(users, sessions).execute(user, payload))

    assert verify_password("new-pass-456", user.password_hash)
    sessions.revoke_all.assert_awaited_once_with(str(user.id), TokenRole.CUSTOMER)


def test_change_password_rejects_wrong_current_password() -> None:
    users = FakeUserRepository()
    profile = register(users)
    user = users.items[profile.email]
    sessions = AsyncMock()

    payload = PasswordChangeIn(current_password="wrong-pass-123", new_password="new-pass-456")
    with pytest.raises(InvalidCurrentPasswordError):
        asyncio.run(ChangePasswordUseCase(users, sessions).execute(user, payload))

    assert verify_password(PASSWORD, user.password_hash)
    sessions.revoke_all.assert_not_awaited()
