"""Настройки бота из общего .env проекта."""

from pathlib import Path

from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

PROJECT_ENV_FILE = Path(__file__).resolve().parents[3] / ".env"


class BotSettings(BaseSettings):
    """Настройки бота поддержки."""

    model_config = SettingsConfigDict(
        env_file=PROJECT_ENV_FILE,
        env_file_encoding="utf-8",
        extra="ignore",
        hide_input_in_errors=True,
    )

    telegram_bot_token: SecretStr = Field(min_length=1)
    telegram_proxy_url: SecretStr = SecretStr("")
    admin_chat_id: int = Field(gt=0)
    database_url: str
