from pydantic import BaseModel, ConfigDict, Field, PositiveInt

from app.utils.schema_mixins import CommonMixin, IdMixin, OffetBasedPaginationMixin


class ReviewBase(BaseModel):
    """Базовая схема для наследования."""

    user_id: PositiveInt
    rating: int = Field(ge=1, le=5, description="Рейтинг")
    message: str = Field(description="Отзыв")


class ReviewListBase(ReviewBase, CommonMixin):
    """Cхема для отображения отзыва в списке, без связей."""

    model_config = ConfigDict(from_attributes=True)


class ReviewListDTO(BaseModel, OffetBasedPaginationMixin):
    """Cхема для отображения списка отзывов, без связей."""

    items: list[ReviewListBase] = Field(description="Список отзывов для текущей страницы")
    model_config = ConfigDict(from_attributes=True)


class ReviewDetailDTO(ReviewBase, CommonMixin):
    """Полная схема отзыва, без связей."""

    model_config = ConfigDict(from_attributes=True)
