from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import PositiveInt
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.database import get_async_session
from app.models import Genre
from app.schemas.genres import GenreCreateDTO, GenreDTO

router = APIRouter(prefix="/genres", tags=["genres"])


@router.post("/", response_model=GenreDTO, status_code=status.HTTP_201_CREATED)
async def create_genre(
    payload: GenreCreateDTO,
    session: AsyncSession = Depends(get_async_session),
):
    """
    Создать жанр.
    Используется для отображения формы создания жанра.
    """
    genre = Genre(**payload.model_dump())
    session.add(genre)
    await session.commit()
    await session.refresh(genre)

    return genre


@router.get("/{genre_id}", response_model=GenreDTO, status_code=status.HTTP_200_OK)
async def get_genre(
    genre_id: PositiveInt,
    session: AsyncSession = Depends(get_async_session),
):
    """
    Посмотреть жанр.
    Используется для перехода на страницу жанра.
    """
    genre = await session.scalar(select(Genre).where(Genre.is_active, Genre.id == genre_id))
    if not genre:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Genre not found or inactive.")

    return genre


@router.get("/", response_model=list[GenreDTO], status_code=status.HTTP_200_OK)
async def get_genres(
    session: AsyncSession = Depends(get_async_session),
):
    """
    Получить список жанров.
    Используется для отображения каталога.
    """
    genres = (await session.scalars(select(Genre).where(Genre.is_active))).all()

    return genres


@router.get("/{genre_id}/books", response_model=list[GenreDTO], status_code=status.HTTP_200_OK)
async def get_genre_books(
    genre_id: PositiveInt,
    session: AsyncSession = Depends(get_async_session),
):
    """
    Получить список книг определенного жанра.
    Используется для фильтрации книг по жанру.
    """
    genre = await session.scalar(
        select(Genre)
        .where(Genre.is_active, Genre.id == genre_id)
        .options(selectinload(Genre.books))
    )
    if not genre:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Genre not found or inactive.")

    books = genre.books
    return books


@router.delete("/{genre_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_genre(
    genre_id: PositiveInt,
    session: AsyncSession = Depends(get_async_session),
):
    """
    Удалить жанр.
    """
    genre = await session.scalar(select(Genre).where(Genre.is_active, Genre.id == genre_id))
    if not genre:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Genre not found or inactive.")

    genre.is_active = False
    await session.commit()
