from pydantic import BaseModel, ConfigDict, Field, PositiveInt

from app.schemas.authors import AuthorDetailDTO, AuthorListDTO
from app.schemas.genres import GenreDetailDTO, GenreListDTO
from app.schemas.reviews import ReviewDetailDTO
from app.schemas.tags import TagDetailDTO, TagListDTO
from app.utils.schema_mixins import CommonMixin, IdMixin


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


class BookListBase(BaseModel, IdMixin):
    """Базовая модель для отображения книги в списке."""

    title: str = Field(description="Название")
    series: str = Field(description="Серия")
    reviews_count: int = Field(ge=0, description="Кол-во отзывов")
    average_rating: float = Field(ge=0, description="Средний рейтинг")
    authors: list[AuthorListDTO] = Field(description="Авторы")
    genres: list[GenreListDTO] = Field(description="Жанры")
    tags: list[TagListDTO] = Field(description="Тэги")


class BookListDTO(BaseModel):
    """Cхема для отображения списка книг с пагинацией."""

    items: list[BookListBase] = Field(description="Книги для текущей страницы")
    total: int = Field(description="Общее количество книг")
    page: int = Field(ge=1, description="Номер текущей страницы")
    page_size: int = Field(ge=1, description="Количество книг на странице")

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
