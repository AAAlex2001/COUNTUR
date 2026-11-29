"""Доступ к активным сессиям авторизации."""

from datetime import UTC, datetime

from sqlalchemy import delete, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.auth.models import AuthSession
from app.core.tokens import AuthToken, TokenClaims, TokenRole


class AuthSessionRepository:
    """Создать, проверить или отозвать сессию входа."""

    def __init__(self, db: AsyncSession) -> None:
        """Подключить сессию базы."""

        self.db = db

    async def create(self, token: AuthToken) -> None:
        """Удалить истёкшие сессии, сохранить новый вход и закоммитить всё вместе."""

        query = delete(AuthSession).where(AuthSession.expires_at <= datetime.now(UTC))
        await self.db.execute(query)

        session = AuthSession(
            id=token.session_id,
            subject=token.subject,
            role=token.role.value,
            expires_at=token.expires_at,
        )
        self.db.add(session)
        await self.db.commit()

    async def is_active(self, claims: TokenClaims) -> bool:
        """Проверить, что сессию ещё не отозвали и она не истекла."""

        query = select(AuthSession.id).where(
            AuthSession.id == claims.session_id,
            AuthSession.subject == claims.subject,
            AuthSession.role == claims.role.value,
            AuthSession.expires_at > datetime.now(UTC),
        )
        session_id = await self.db.scalar(query)
        return session_id is not None

    async def revoke(self, claims: TokenClaims) -> None:
        """Удалить сессию этого токена и закоммитить."""

        query = delete(AuthSession).where(
            AuthSession.id == claims.session_id,
            AuthSession.subject == claims.subject,
            AuthSession.role == claims.role.value,
        )
        await self.db.execute(query)
        await self.db.commit()

    async def revoke_all(self, subject: str, role: TokenRole) -> None:
        """Отозвать все сессии владельца и закоммитить вместе с остальными изменениями."""

        query = delete(AuthSession).where(
            AuthSession.subject == subject,
            AuthSession.role == role.value,
        )
        await self.db.execute(query)
        await self.db.commit()
