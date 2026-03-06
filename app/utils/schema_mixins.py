from pydantic import AwareDatetime, Field, PositiveInt


class IdMixin:
    """
    Миксин для валидации поля ID.
    """

    id: PositiveInt = Field(description="Уникальный идентификатор")


class IsActiveMixin:
    """
    Миксин для валидации поля is_active.
    """

    is_active: bool = Field(description="Активность")


class TimestampMixin:
    """
    Миксин для валидации полей created_at и updated_at.
    """

    created_at: AwareDatetime = Field(description="Дата и время создания в UTC")
    updated_at: AwareDatetime = Field(description="Дата и время обновления в UTC")


class CommonMixin(IdMixin, IsActiveMixin, TimestampMixin):
    """Общие поля для всех DTO."""

    pass
