from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.reviews import Review


async def calc_review_stats(session: AsyncSession, book_id: int) -> tuple[float, int]:
    """Подсчет статистики по отзывам."""
    row = (
        await session.execute(
            select(
                func.avg(Review.rating).label("avg"),
                func.count(Review.id).label("count"),
            ).where(Review.book_id == book_id, Review.is_active)
        )
    ).first()
    return round(float(row.avg), 2) if row else 0.0, row.count if row else 0
