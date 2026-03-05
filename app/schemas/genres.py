from pydantic import AwareDatetime, BaseModel, ConfigDict, Field, PositiveInt


class GenreBase(BaseModel):
    title: str = Field(max_length=100, description="Жанр")


class GenreCreateDTO(GenreBase):
    pass


class GenreDTO(GenreBase):
    id: PositiveInt = Field(description="Уникальный идентификатор")
    created_at: AwareDatetime = Field(description="Дата и время создания в UTC")
    updated_at: AwareDatetime = Field(description="Дата и время обновления в UTC")
    is_active: bool = Field(description="Активность")

    model_config = ConfigDict(from_attributes=True)


class GenreUpdateDTO(GenreBase):
    pass
