"""Сценарий проверки доступности API."""

from app.core.schemas import HealthOut


class GetHealthUseCase:
    """Проверка доступности API."""

    def execute(self) -> HealthOut:
        """Сообщить, что приложение принимает запросы."""

        return HealthOut.from_status("ok")
