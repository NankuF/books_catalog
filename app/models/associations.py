# Промежуточная таблица для связи авторов и книг
from sqlalchemy import Column, ForeignKey, Integer, Table

from app.database import Base

# Неэффективно (вызовет N+1 при доступе к book.authors)
# books = await session.scalars(select(Book))
# Эффективно (загрузит авторов сразу)
# books = await session.scalars(select(Book).options(selectinload(Book.authors))
authors_books = Table(
    "authors_books",
    Base.metadata,
    Column(
        "author_id",
        Integer,
        ForeignKey("authors.id", ondelete="CASCADE"),
        primary_key=True,
        index=True,
    ),
    Column(
        "book_id",
        Integer,
        ForeignKey("books.id", ondelete="CASCADE"),
        primary_key=True,
        index=True,
    ),
)

books_genres = Table(
    "books_genres",
    Base.metadata,
    Column(
        "book_id",
        Integer,
        ForeignKey("books.id", ondelete="CASCADE"),
        primary_key=True,
        index=True,
    ),
    Column(
        "genre_id",
        Integer,
        ForeignKey("genres.id", ondelete="CASCADE"),
        primary_key=True,
        index=True,
    ),
)

books_tags = Table(
    "books_tags",
    Base.metadata,
    Column(
        "book_id",
        Integer,
        ForeignKey("books.id", ondelete="CASCADE"),
        primary_key=True,
        index=True,
    ),
    Column(
        "tag_id",
        Integer,
        ForeignKey("tags.id", ondelete="CASCADE"),
        primary_key=True,
        index=True,
    ),
)
