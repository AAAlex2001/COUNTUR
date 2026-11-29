"""Вход и выход администратора."""

from typing import Annotated

from fastapi import APIRouter, Depends, Request, Response, status

from app.admin.dependencies import (
    ADMIN_COOKIE,
    clear_admin_cookie,
    get_current_admin_usecase,
    get_login_usecase,
    set_admin_cookie,
)
from app.admin.schemas import AdminLoginIn, AdminOut
from app.admin.usecases.get_current_admin import GetCurrentAdminUseCase
from app.admin.usecases.login_admin import LoginAdminUseCase
from app.auth.dependencies import get_logout_usecase
from app.auth.usecases.logout import LogoutUseCase
from app.core.tokens import TokenRole

router = APIRouter(prefix="/admin/auth", tags=["admin: auth"])


@router.post("/login")
async def login(
    payload: AdminLoginIn,
    response: Response,
    usecase: Annotated[LoginAdminUseCase, Depends(get_login_usecase)],
) -> AdminOut:
    """Вход в административную панель. Выдаёт cookie с токеном."""

    admin, token = await usecase.execute(payload)
    set_admin_cookie(response, token.value)

    return admin


@router.post("/logout", status_code=status.HTTP_204_NO_CONTENT)
async def logout(
    request: Request,
    response: Response,
    usecase: Annotated[LogoutUseCase, Depends(get_logout_usecase)],
) -> None:
    """Отозвать сессию и удалить cookie."""

    await usecase.execute(request.cookies.get(ADMIN_COOKIE), TokenRole.ADMIN)
    clear_admin_cookie(response)


@router.get("/me")
async def me(
    request: Request,
    usecase: Annotated[GetCurrentAdminUseCase, Depends(get_current_admin_usecase)],
) -> AdminOut:
    """Текущий администратор по cookie. Панель вызывает при открытии страницы."""

    return await usecase.execute(request.cookies.get(ADMIN_COOKIE))
