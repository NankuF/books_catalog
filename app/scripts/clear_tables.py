import asyncio

from sqlalchemy import text

from app.database import Base, async_session_maker
from app import models


async def clear_all_tables():
    """
    Очищает все таблицы в базе данных.
    ОПАСНО: Удаляет ВСЕ данные без возможности восстановления!
    """
    async with async_session_maker() as session:
        try:
            # Получаем список всех таблиц в обратном порядке (для FK)
            tables = reversed(Base.metadata.sorted_tables)

            for table in tables:
                # Отключаем триггеры FK на время очистки (PostgreSQL)
                await session.execute(text("SET CONSTRAINTS ALL DEFERRED"))
                await session.execute(table.delete())
                print(f"Очищена таблица: {table.name}")

            await session.commit()
            print("Все таблицы успешно очищены!")

        except Exception as e:
            await session.rollback()
            print(f"Ошибка при очистке: {e}")
            raise


if __name__ == "__main__":
    asyncio.run(clear_all_tables())
