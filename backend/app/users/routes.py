"""Регистрация, вход, выход и профиль покупателя."""

from typing import Annotated

from fastapi import APIRouter, Depends, Request, Response, status

from app.auth.dependencies import get_logout_usecase
from app.auth.usecases.logout import LogoutUseCase
from app.core.tokens import TokenRole
from app.users.dependencies import (
    USER_COOKIE,
    CurrentUser,
    clear_user_cookie,
    get_change_password_usecase,
    get_login_usecase,
    get_register_usecase,
    get_update_profile_usecase,
    set_user_cookie,
)
from app.users.schemas import (
    PasswordChangeIn,
    UserLoginIn,
    UserOut,
    UserRegisterIn,
    UserUpdateIn,
)
from app.users.usecases.change_password import ChangePasswordUseCase
from app.users.usecases.get_profile import GetProfileUseCase
from app.users.usecases.login_user import LoginUserUseCase
from app.users.usecases.register_user import RegisterUserUseCase
from app.users.usecases.update_profile import UpdateProfileUseCase

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/register", status_code=status.HTTP_201_CREATED)
async def register(
    payload: UserRegisterIn,
    response: Response,
    usecase: Annotated[RegisterUserUseCase, Depends(get_register_usecase)],
) -> UserOut:
    """Регистрация. Сразу выдаёт cookie со входом."""

    user, token = await usecase.execute(payload)
    set_user_cookie(response, token.value)

    return user


@router.post("/login")
async def login(
    payload: UserLoginIn,
    response: Response,
    usecase: Annotated[LoginUserUseCase, Depends(get_login_usecase)],
) -> UserOut:
    """Вход по email и паролю. Выдаёт cookie с токеном."""

    user, token = await usecase.execute(payload)
    set_user_cookie(response, token.value)

    return user


@router.post("/logout", status_code=status.HTTP_204_NO_CONTENT)
async def logout(
    request: Request,
    response: Response,
    usecase: Annotated[LogoutUseCase, Depends(get_logout_usecase)],
) -> None:
    """Отозвать сессию и удалить cookie."""

    await usecase.execute(request.cookies.get(USER_COOKIE), TokenRole.CUSTOMER)
    clear_user_cookie(response)


@router.get("/me")
async def me(
    user: CurrentUser,
    usecase: Annotated[GetProfileUseCase, Depends()],
) -> UserOut:
    """Текущий покупатель по cookie. Сайт вызывает при открытии страницы."""

    return usecase.execute(user)


@router.patch("/me")
async def update_me(
    payload: UserUpdateIn,
    user: CurrentUser,
    usecase: Annotated[UpdateProfileUseCase, Depends(get_update_profile_usecase)],
) -> UserOut:
    """Изменение профиля: имя, контакты, адрес, уведомления."""

    return await usecase.execute(user, payload)


@router.post("/password", status_code=status.HTTP_204_NO_CONTENT)
async def change_password(
    payload: PasswordChangeIn,
    response: Response,
    user: CurrentUser,
    usecase: Annotated[ChangePasswordUseCase, Depends(get_change_password_usecase)],
) -> None:
    """Сменить пароль и завершить все активные сессии покупателя."""

    await usecase.execute(user, payload)
    clear_user_cookie(response)
