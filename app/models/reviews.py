from sqlalchemy import ForeignKey, Integer, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base
from app.utils.model_mixins import IdMixin, IsActiveMixin, TimestampMixin


class Review(Base, IdMixin, IsActiveMixin, TimestampMixin):
    """
    Модель отзыва пользователя на книгу.
    """

    __tablename__ = "reviews"

    message: Mapped[str] = mapped_column(Text, nullable=False)
    # Рекомендуется добавить рейтинг (1-5 или 1-10)
    rating: Mapped[int] = mapped_column(Integer, nullable=True)

    user_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True
    )
    book_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("books.id", ondelete="CASCADE"), nullable=False, index=True
    )
    user: Mapped["User"] = relationship("User", back_populates="reviews")
    book: Mapped["Book"] = relationship("Book", back_populates="reviews")
