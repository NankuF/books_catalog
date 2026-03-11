from pydantic import BaseModel, ConfigDict, Field, PositiveInt

from app.schemas.authors import AuthorDetailDTO, AuthorListBase
from app.schemas.genres import GenreDetailDTO, GenreListBase
from app.schemas.reviews import ReviewDetailDTO
from app.schemas.tags import TagDetailDTO, TagListBase
from app.utils.schema_mixins import CommonMixin, OffetBasedPaginationMixin


class BookBase(BaseModel):
    """Базовая схема для наследования."""

    title: str = Field(description="Название")
    description: str = Field(default="", description="Описание")
    series: str = Field(description="Серия")
    filepath: str = Field(description="Путь до файла")


class BookCreateDTO(BookBase):
    """Схема для создания книги."""

    author_ids: list[PositiveInt] = Field(description="Авторы")
    genre_ids: list[PositiveInt] = Field(description="Жанры")


# FIXME
class BookPutUpdateDTO(BookBase):
    """Схема для полного обновления книги, без связей."""

    pass


class BookListBase(BaseModel, CommonMixin):
    """Базовая модель для отображения книги в списке."""

    title: str = Field(description="Название")
    description: str = Field(default="", description="Описание")
    series: str = Field(description="Серия")
    reviews_count: int = Field(ge=0, description="Кол-во отзывов")
    average_rating: float = Field(ge=0, description="Средний рейтинг")
    authors: list[AuthorListBase] = Field(description="Авторы")
    genres: list[GenreListBase] = Field(description="Жанры")
    tags: list[TagListBase] = Field(description="Тэги")


class BookListDTO(BaseModel, OffetBasedPaginationMixin):
    """Cхема для отображения списка книг с пагинацией."""

    items: list[BookListBase] = Field(description="Список книг для текущей страницы")

    model_config = ConfigDict(from_attributes=True)


class BookDetailDTO(BookBase, CommonMixin):
    """Полная схема книги."""

    reviews_count: int = Field(ge=0, description="Кол-во отзывов")
    average_rating: float = Field(ge=0, description="Средний рейтинг")
    authors: list[AuthorDetailDTO] = Field(description="Авторы")
    genres: list[GenreDetailDTO] = Field(description="Жанры")
    tags: list[TagDetailDTO] = Field(description="Тэги")
    reviews: list[ReviewDetailDTO] = Field(description="Отзывы")

    model_config = ConfigDict(from_attributes=True)


# TODO сделать
# class BookPatchUpdateDTO(BaseModel):
# pass
