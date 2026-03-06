from sqlalchemy import String, Text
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
