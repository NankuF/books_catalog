from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base
from app.models.associations import books_genres
from app.utils.model_mixins import IdMixin, IsActiveMixin, TimestampMixin


class Genre(Base, IdMixin, TimestampMixin, IsActiveMixin):
    """
    Модель жанра книги.
    """

    __tablename__ = "genres"
    title: Mapped[str] = mapped_column(String(100), unique=True, index=True, nullable=False)

    books: Mapped[list["Book"]] = relationship(
        "Book", secondary=books_genres, back_populates="genres"
    )
