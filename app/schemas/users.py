from pydantic import AwareDatetime, BaseModel, ConfigDict, EmailStr, Field, PositiveInt


class UserDTO(BaseModel):
    id: PositiveInt = Field(description="Уникальный идентификатор")
    created_at: AwareDatetime = Field(description="Дата и время создания в UTC")
    updated_at: AwareDatetime = Field(description="Дата и время обновления в UTC")
    is_active: bool = Field(description="Активность")
    is_superuser: bool = Field(description="Администратор")
    is_verified: bool = Field(description="Верифицирован")
    email: EmailStr = Field(description="Email")
    role: str = Field(description="Роль")
    model_config = ConfigDict(from_attributes=True)


class UserCreateDTO(BaseModel):
    email: EmailStr = Field(description="Email")
    password: str = Field(
        min_length=1, max_length=255, description="Упрощенный пароль для тестирования"
    )
    role: str = Field(default="user", pattern="^(user)$", description="Базовая роль")


# class UserUpdateDTO(BaseModel):
#     user_id: int = Field(description="ID пользователя")
#     role: str = Field(default="user", pattern="^(user)$", description="Роль")


# class ChangeEmailDTO(BaseModel):
#     user_id: int = Field(description="ID пользователя")
#     email: EmailStr = Field(description="Email")


# class ChangePasswordDTO(BaseModel):
#     user_id: int = Field(description="ID пользователя")
#     password: str = Field(description="Пароль")


# class ChangeIsSuperuserDTO(BaseModel):
#     user_id: int = Field(description="ID пользователя")
#     is_superuser: bool = Field(description="Администратор")


# class ChangeIsVerifiedDTO(BaseModel):
#     user_id: int = Field(description="ID пользователя")
#     is_verified: bool = Field(description="Верифицирован")
