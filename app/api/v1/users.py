from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.auth import hash_password
from app.database import get_async_session
from app.models.users import User
from app.schemas.users import UserCreateDTO, UserDTO

router = APIRouter(prefix="/users", tags=["users"])


@router.post("/register", response_model=UserDTO, status_code=status.HTTP_201_CREATED)
async def create_user(
    payload: UserCreateDTO,
    session: AsyncSession = Depends(get_async_session),
):
    """
    Регистрация пользователя в системе.
    """
    user = (
        await session.scalars(select(User).where(User.is_active, User.email == payload.email))
    ).first()
    if user:
        raise HTTPException(status.HTTP_400_BAD_REQUEsST, "User already exists.")

    new_user = User(
        email=payload.email, hashed_password=hash_password(payload.password), role=payload.role
    )
    session.add(new_user)
    await session.commit()
    await session.refresh(new_user)
    return new_user


# @router.post("/login", status_code=status.HTTP_200_OK)
# async def login():
#     """
#     Вход в систему.
#     """
#     return {"message": "not implemented"}


# @router.post("/logout", status_code=status.HTTP_200_OK)
# async def logout():
#     """
#     Выход из системы.
#     """
#     return {"message": "not implemented"}
