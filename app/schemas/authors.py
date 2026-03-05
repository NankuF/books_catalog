from pydantic import AwareDatetime, BaseModel, ConfigDict, Field, PositiveInt


class AuthorBase(BaseModel):
    name: str = Field(description="ФИО")
    description: str = Field(default="", description="Описание")


class AuthorCreateDTO(AuthorBase):
    pass


class AuthorDTO(AuthorBase):
    id: PositiveInt = Field(description="Уникальный идентификатор")
    created_at: AwareDatetime = Field(description="Дата и время создания в UTC")
    updated_at: AwareDatetime = Field(description="Дата и время обновления в UTC")
    is_active: bool = Field(description="Активность")

    model_config = ConfigDict(from_attributes=True)


class AuthorUpdateDTO(BaseModel):
    name: str | None = Field(default=None, description="ФИО")
    description: str | None = Field(default=None, description="Описание")
