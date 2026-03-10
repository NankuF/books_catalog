from pydantic import BaseModel, ConfigDict, Field

from app.utils.schema_mixins import CommonMixin, IdMixin, OffetBasedPaginationMixin


class AuthorBase(BaseModel):
    """Базовая схема для наследования."""

    name: str = Field(description="ФИО")
    description: str = Field(default="", description="Описание")


class AuthorCreateDTO(AuthorBase):
    """Схема для создания автора, без связей."""

    pass


# FIXME
class AuthorUpdateDTO(BaseModel):
    """Схема для обновления автора, без связей."""

    name: str | None = Field(default=None, description="ФИО")
    description: str | None = Field(default=None, description="Описание")


class AuthorListBase(BaseModel, IdMixin):
    """Базовая модель для отображения автора в списке."""

    name: str = Field(description="ФИО")


class AuthorListDTO(BaseModel, OffetBasedPaginationMixin):
    """Cхема для отображения списка авторов, без связей."""

    items: list[AuthorListBase] = Field(description="Список авторов для текущей страницы")

    model_config = ConfigDict(from_attributes=True)


class AuthorDetailDTO(AuthorBase, CommonMixin):
    """Полная схема автора, без связей."""

    model_config = ConfigDict(from_attributes=True)
