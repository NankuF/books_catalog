from fastapi import APIRouter, Depends, HTTPException, Query, status
from pydantic import PositiveInt
from sqlalchemy import asc, desc, func, or_, select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.database import get_async_session
from app.models import Book
from app.models.authors import Author
from app.models.genres import Genre
from app.schemas.books import BookCreateDTO, BookDetailDTO, BookListDTO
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

    result = await calc_review_stats(
        session=session, book_ids=[book.id]
    )
    book.average_rating, book.reviews_count = result[book.id]

    return book


@router.get("/", response_model=BookListDTO, status_code=status.HTTP_200_OK)
async def get_all_books(
    session: AsyncSession = Depends(get_async_session),
    page: PositiveInt = Query(1, ge=1),
    page_size: PositiveInt = Query(1, ge=1, le=100),
    newest: bool = Query(True, description="Сначала новые"),
    search: str | None = Query(None, min_length=1, description="Поиск по названию/описанию"),
):
    """Список книг."""

    where_criteria = [Book.is_active.is_(True)]
    order_criteria = (
        (desc(Book.created_at), desc(Book.id)) if newest else (asc(Book.created_at), asc(Book.id))
    )

    # Базовый запрос total
    total_stmt = select(func.count()).select_from(Book).where(*where_criteria)
    rank_col = None
    if search is not None:
        search_value = search.strip()
        if search_value:
            # строим два tsquery для одной и той же фразы
            ts_query_en = func.websearch_to_tsquery('english', search_value)
            ts_query_ru = func.websearch_to_tsquery('russian', search_value)
            # Ищем совпадение в любой конфигурации и добавляем в общий фильтр
            ts_match_any = or_(
                Book.tsv_en.op('@@')(ts_query_en),
                Book.tsv_ru.op('@@')(ts_query_ru),
            )
            where_criteria.append(ts_match_any)
            # берем ранг максимальный из двух
            rank_col = func.greatest(
                func.ts_rank_cd(Book.tsv_en, ts_query_en),
                func.ts_rank_cd(Book.tsv_ru, ts_query_ru),
            ).label("rank")
            # total с учётом полнотекстового фильтра
            total_stmt = select(func.count()).select_from(Book).where(*where_criteria)

    total_books = await session.scalar(total_stmt) or 0

    # Основной запрос (если есть поиск — добавим ранг в выборку и сортировку)
    if rank_col is not None:
        books_stmt = (
            select(Book, rank_col)
            .where(*where_criteria)
            .options(
                selectinload(Book.genres),
                selectinload(Book.authors),
                selectinload(Book.tags),
                selectinload(Book.reviews),
            )
            .order_by(desc(rank_col), *order_criteria)
            .offset((page - 1) * page_size)
            .limit(page_size)
        )
    else:
        books_stmt = (
            select(Book)
            .where(*where_criteria)
            .options(
                selectinload(Book.genres),
                selectinload(Book.authors),
                selectinload(Book.tags),
                selectinload(Book.reviews),
            )
            .order_by(*order_criteria)
            .offset((page - 1) * page_size)
            .limit(page_size)
        )

    books = (await session.scalars(books_stmt)).all()

    stats_map = await calc_review_stats(session, book_ids=[book.id for book in books])
    for book in books:
        book.average_rating, book.reviews_count = stats_map.get(book.id, (0.0, 0))

    return {"items": books, "total": total_books, "page": page, "page_size": page_size}
