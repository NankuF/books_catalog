from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.reviews import Review


async def calc_review_stats(
    session: AsyncSession, book_ids: list[int]
) -> dict[int, tuple[float, int]]:
    """Подсчет статистики по отзывам."""
    result = await session.execute(
        select(
            Review.book_id,
            func.avg(Review.rating).label("avg"),
            func.count(Review.id).label("count"),
        )
        .where(Review.book_id.in_(book_ids), Review.is_active)
        .group_by(Review.book_id)
    )
    return {
        row.book_id: (round(float(row.avg), 2) if row else 0.0, row.count if row else 0)
        for row in result
    }
