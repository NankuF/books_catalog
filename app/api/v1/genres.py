from fastapi import APIRouter, Depends, HTTPException, Query, status
from pydantic import PositiveInt
from sqlalchemy import asc, desc, func, select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.database import get_async_session
from app.models import Genre
from app.models.books import Book
from app.schemas.books import BookListDTO
from app.schemas.genres import GenreCreateDTO, GenreDetailDTO, GenreListDTO
from app.utils.counters import calc_review_stats

router = APIRouter(prefix="/genres", tags=["genres"])


@router.post("/", response_model=GenreDetailDTO, status_code=status.HTTP_201_CREATED)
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


@router.get("/{genre_id}", response_model=GenreDetailDTO, status_code=status.HTTP_200_OK)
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


@router.get("/", response_model=GenreListDTO, status_code=status.HTTP_200_OK)
async def get_genres(
    session: AsyncSession = Depends(get_async_session),
    page: PositiveInt = Query(1, ge=1),
    page_size: PositiveInt = Query(1, ge=1, le=100),
):
    """
    Получить список жанров.
    Используется для отображения каталога.
    """
    total_genres = await session.scalar(select(func.count(Genre.id)).where(Genre.is_active))

    genres = (
        await session.scalars(
            select(Genre).where(Genre.is_active).offset((page - 1) * page_size).limit(page_size)
        )
    ).all()

    return {"items": genres, "total": total_genres, "page": page, "page_size": page_size}


@router.get("/{genre_id}/books", response_model=BookListDTO, status_code=status.HTTP_200_OK)
async def get_genre_books(
    genre_id: PositiveInt,
    page: PositiveInt = Query(1, ge=1),
    page_size: PositiveInt = Query(1, ge=1, le=100),
    newest: bool = Query(True, description="Сначала новые"),
    session: AsyncSession = Depends(get_async_session),
):
    """
    Получить список книг определенного жанра.
    Используется для фильтрации книг по жанру.
    """
    genre = await session.scalar(select(Genre).where(Genre.is_active, Genre.id == genre_id))
    if not genre:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Genre not found or inactive.")

    where_criteria = (Book.is_active, Book.genres.any(Genre.id == genre_id))
    order_criteria = (
        (desc(Book.created_at), desc(Book.id)) if newest else (asc(Book.created_at), asc(Book.id))
    )

    total_books = await session.scalar(select(func.count(Book.id)).where(*where_criteria)) or 0

    books = (
        await session.scalars(
            select(Book)
            .where(*where_criteria)
            .options(
                selectinload(Book.authors),
                selectinload(Book.tags),
                selectinload(Book.genres),
            )
            .order_by(*order_criteria)
            .offset((page - 1) * page_size)
            .limit(page_size)
        )
    ).all()

    if books:
        stats_map = await calc_review_stats(session=session, book_ids=[book.id for book in books])
        for book in books:
            book.average_rating, book.reviews_count = stats_map.get(book.id, (0.0, 0))

    return {"items": books, "total": total_books, "page": page, "page_size": page_size}


# FIXME решить как удалять/скрывать связанные объекты
# @router.delete("/{genre_id}", status_code=status.HTTP_204_NO_CONTENT)
# async def delete_genre(
#     genre_id: PositiveInt,
#     session: AsyncSession = Depends(get_async_session),
# ):
#     """
#     Удалить жанр.
#     """
#     genre = await session.scalar(select(Genre).where(Genre.is_active, Genre.id == genre_id))
#     if not genre:
#         raise HTTPException(status.HTTP_404_NOT_FOUND, "Genre not found or inactive.")

#     genre.is_active = False
#     await session.commit()
