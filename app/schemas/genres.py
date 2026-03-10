from pydantic import BaseModel, ConfigDict, Field

from app.utils.schema_mixins import CommonMixin, IdMixin, OffetBasedPaginationMixin


class GenreBase(BaseModel):
    """Базовая схема для наследования."""

    title: str = Field(max_length=100, description="Жанр")


class GenreCreateDTO(GenreBase):
    """Схема для создания жанра, без связей."""

    pass


# FIXME
class GenreUpdateDTO(GenreBase):
    """Схема для обновления жанра, без связей."""

    pass


class GenreListBase(GenreBase, IdMixin):
    """Базовая модель для отображения жанра в списке."""

    pass


class GenreListDTO(BaseModel, OffetBasedPaginationMixin):
    """Cхема для отображения жанра в списке, без связей."""

    items: list[GenreListBase] = Field(description="Список жанров для текущей страницы")

    model_config = ConfigDict(from_attributes=True)


class GenreDetailDTO(GenreBase, CommonMixin):
    """Полная схема жанра, без связей."""

    model_config = ConfigDict(from_attributes=True)
