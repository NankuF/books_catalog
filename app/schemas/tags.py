from pydantic import BaseModel, ConfigDict, Field

from app.utils.schema_mixins import CommonMixin, IdMixin, OffetBasedPaginationMixin


class TagBase(BaseModel):
    """Базовая схема для наследования."""

    title: str = Field(description="Название")


class TagListBase(TagBase, IdMixin):
    """Cхема для отображения тэга в списке, без связей."""

    model_config = ConfigDict(from_attributes=True)


class TagListDTO(BaseModel, OffetBasedPaginationMixin):
    """Cхема для отображения списка тэгов, без связей."""

    items: list[TagListBase] = Field(description="Список тэгов для текущей страницы")
    model_config = ConfigDict(from_attributes=True)


class TagDetailDTO(TagBase, CommonMixin):
    """Полная схема тэга, без связей."""

    model_config = ConfigDict(from_attributes=True)
