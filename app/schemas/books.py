from pydantic import AwareDatetime, BaseModel, ConfigDict, Field, PositiveInt

from app.schemas.authors import AuthorDTO
from app.schemas.genres import GenreDTO


class BookBase(BaseModel):
    title: str = Field(description="ФИО")
    description: str = Field(default="", description="Описание")
    series: str = Field(description="Серия")
    filepath: str = Field(description="Путь до файла")
    author_ids: list[PositiveInt] = Field(description="Авторы")
    genre_ids: list[PositiveInt] = Field(description="Жанры")


class BookCreateDTO(BookBase):
    pass

class BookShortDTO(BaseModel):
    id: PositiveInt = Field(description="Уникальный идентификатор")
    created_at: AwareDatetime = Field(description="Дата и время создания в UTC")
    updated_at: AwareDatetime = Field(description="Дата и время обновления в UTC")
    is_active: bool = Field(description="Активность")

    model_config = ConfigDict(from_attributes=True)

    title: str = Field(description="ФИО")
    description: str = Field(default="", description="Описание")
    series: str = Field(description="Серия")
    filepath: str = Field(description="Путь до файла")

class BookDTO(BaseModel):
    id: PositiveInt = Field(description="Уникальный идентификатор")
    created_at: AwareDatetime = Field(description="Дата и время создания в UTC")
    updated_at: AwareDatetime = Field(description="Дата и время обновления в UTC")
    is_active: bool = Field(description="Активность")

    model_config = ConfigDict(from_attributes=True)

    title: str = Field(description="ФИО")
    description: str = Field(default="", description="Описание")
    series: str = Field(description="Серия")
    filepath: str = Field(description="Путь до файла")
    authors: list[AuthorDTO] = Field(description="Авторы")
    genres: list[GenreDTO] = Field(description="Жанры")


class BookPutUpdateDTO(BookBase):
    pass


# TODO сделать
# class BookPatchUpdateDTO(BaseModel):
# pass
