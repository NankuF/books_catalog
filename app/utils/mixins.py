from datetime import UTC, datetime

from sqlalchemy import Boolean, DateTime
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
