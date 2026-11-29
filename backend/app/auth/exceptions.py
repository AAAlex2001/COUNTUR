"""Ошибки авторизации. Общий обработчик переводит их в HTTP 401."""


class AuthenticationRequiredError(Exception):
    """Для доступа к аккаунту требуется вход."""
