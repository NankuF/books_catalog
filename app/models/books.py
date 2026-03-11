from sqlalchemy import Computed, Index, String, Text
from sqlalchemy.dialects.postgresql import TSVECTOR
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base
from app.models.associations import authors_books, books_genres, books_tags
from app.utils.model_mixins import IdMixin, IsActiveMixin, TimestampMixin


class Book(Base, IdMixin, TimestampMixin, IsActiveMixin):
    """
    Модель книги.
    """

    __tablename__ = "books"
    title: Mapped[str] = mapped_column(String(100), index=True, nullable=False)
    description: Mapped[str] = mapped_column(Text, default="", nullable=False)
    filepath: Mapped[str] = mapped_column(String(200), default="", nullable=False)
    series: Mapped[str] = mapped_column(String(100), default="", nullable=False)

    authors: Mapped[list["Author"]] = relationship(
        "Author", secondary=authors_books, back_populates="books"
    )
    genres: Mapped[list["Genre"]] = relationship(
        "Genre", secondary=books_genres, back_populates="books"
    )
    tags: Mapped[list["Tag"]] = relationship("Tag", secondary=books_tags, back_populates="books")

    reviews: Mapped[list["Review"]] = relationship("Review", back_populates="book")

    # Вектор для английского языка
    tsv_en: Mapped[TSVECTOR] = mapped_column(
        TSVECTOR,
        Computed(
            """
            setweight(to_tsvector('english', coalesce(title, '')), 'A')
            || setweight(to_tsvector('english', coalesce(description, '')), 'B')
            """,
            persisted=True,
        ),
        nullable=False,
    )

    # Вектор для русского языка
    tsv_ru: Mapped[TSVECTOR] = mapped_column(
        TSVECTOR,
        Computed(
            """
            setweight(to_tsvector('russian', coalesce(title, '')), 'A')
            || setweight(to_tsvector('russian', coalesce(description, '')), 'B')
            """,
            persisted=True,
        ),
        nullable=False,
    )

    # Индексы для ускорения поиска
    __table_args__ = (
        Index("ix_books_tsv_en_gin", "tsv_en", postgresql_using="gin"),
        Index("ix_books_tsv_ru_gin", "tsv_ru", postgresql_using="gin"),
    )
