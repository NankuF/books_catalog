from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import PositiveInt
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.database import get_async_session
from app.models import Book
from app.models.authors import Author
from app.models.genres import Genre
from app.schemas.books import BookCreateDTO, BookDetailDTO
from app.utils.counters import calc_review_stats

router = APIRouter(prefix="/books", tags=["books"])


@router.post("/", response_model=BookDetailDTO, status_code=status.HTTP_201_CREATED)
async def create_book(
    payload: BookCreateDTO,
    session: AsyncSession = Depends(get_async_session),
):
    """
    Создать книгу.
    Используется как форма для добавления книги на сайт.
    """
    genres = (
        await session.scalars(select(Genre).where(Genre.is_active, Genre.id.in_(payload.genre_ids)))
    ).all()

    found_genre_ids = {genre.id for genre in genres}
    missing_genres = set(payload.genre_ids) - found_genre_ids
    if missing_genres:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail=f"Genres not found: {missing_genres}"
        )

    authors = (
        await session.scalars(
            select(Author).where(Author.is_active, Author.id.in_(payload.author_ids))
        )
    ).all()

    found_author_ids = {author.id for author in authors}
    missing_authors = set(payload.author_ids) - found_author_ids
    if missing_authors:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail=f"Authors not found: {missing_authors}"
        )

    book = Book(**payload.model_dump(exclude={"author_ids", "genre_ids"}))
    book.genres = genres
    book.authors = authors

    session.add(book)
    await session.commit()

    return book


@router.get("/{book_id}", response_model=BookDetailDTO, status_code=status.HTTP_200_OK)
async def get_book(
    book_id: PositiveInt,
    session: AsyncSession = Depends(get_async_session),
):
    """
    Используется для перехода на страницу с описанием книги.
    """
    book = await session.scalar(
        select(Book)
        .where(Book.is_active, Book.id == book_id)
        .options(
            selectinload(Book.authors),
            selectinload(Book.genres),
            selectinload(Book.tags),
            selectinload(Book.reviews),
        )
    )
    if not book:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Book not found or inactive")

    book.average_rating, book.reviews_count = await calc_review_stats(
        session=session, book_id=book.id
    )

    return book
