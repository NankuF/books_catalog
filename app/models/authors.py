from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base
from app.models.associations import authors_books
from app.utils.model_mixins import IdMixin, IsActiveMixin, TimestampMixin


class Author(Base, IdMixin, TimestampMixin, IsActiveMixin):
    """
    Модель автора книг.
    """

    __tablename__ = "authors"
    name: Mapped[str] = mapped_column(String(255), unique=True, index=True, nullable=False)
    description: Mapped[str] = mapped_column(String(1000), default="", nullable=False)

    books: Mapped[list["Book"]] = relationship(
        "Book", secondary=authors_books, back_populates="authors"
    )
