from pydantic import BaseModel, ConfigDict, Field

from app.utils.schema_mixins import CommonMixin, IdMixin


class TagBase(BaseModel):
    """Базовая схема для наследования."""

    title: str = Field(description="Название")


class TagListDTO(TagBase, IdMixin):
    """Cхема для отображения тэга в списке, без связей."""

    model_config = ConfigDict(from_attributes=True)


class TagDetailDTO(TagBase, CommonMixin):
    """Полная схема тэга, без связей."""

    model_config = ConfigDict(from_attributes=True)
