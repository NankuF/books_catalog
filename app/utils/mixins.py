from datetime import UTC, datetime

from sqlalchemy import Boolean, DateTime, Select, select
from sqlalchemy.orm import Mapped, mapped_column


class IdMixin:
    """
    Миксин для автоматического добавления поля ID.
    """

    id: Mapped[int] = mapped_column(primary_key=True)


class IsActiveMixin:
    """
    Миксин для автоматического добавления поля is_active.
    """

    is_active: Mapped[bool] = mapped_column(Boolean, default=True)

    @classmethod
    def get_active(cls) -> Select:
        """
        Возвращает запрос select, отфильтрованный по активным записям.
        Не выполняет запрос, только формирует его.
        Использование: session.scalars(User.get_active())
        """
        return select(cls).where(cls.is_active)


class TimestampMixin:
    """
    Миксин для автоматического добавления полей created_at и updated_at.
    """

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(UTC),
        index=True,
        nullable=False,
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(UTC),
        onupdate=lambda: datetime.now(UTC),
        index=True,
        nullable=False,
    )
