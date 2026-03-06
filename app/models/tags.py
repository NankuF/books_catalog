from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base
from app.models.associations import books_tags
from app.utils.model_mixins import IdMixin, IsActiveMixin, TimestampMixin


class Tag(Base, IdMixin, TimestampMixin, IsActiveMixin):
    """
    Модель тэга для книг.
    """

    __tablename__ = "tags"
    title: Mapped[str] = mapped_column(String(100), unique=True, index=True, nullable=False)

    books: Mapped[list["Book"]] = relationship("Book", secondary=books_tags, back_populates="tags")
