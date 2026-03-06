from pydantic import BaseModel, ConfigDict, Field

from app.utils.schema_mixins import CommonMixin, IdMixin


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


class AuthorListDTO(BaseModel, IdMixin):
    """Cхема для отображения автора в списке, без связей."""

    name: str = Field(description="ФИО")

    model_config = ConfigDict(from_attributes=True)


class AuthorDetailDTO(AuthorBase, CommonMixin):
    """Полная схема автора, без связей."""

    model_config = ConfigDict(from_attributes=True)
