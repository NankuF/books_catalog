import asyncio

from sqlalchemy import select

from app.auth import hash_password
from app.database import async_session_maker
from app.models import Author, Book, Genre, User


async def db_seed():
    async with async_session_maker() as session:
        exists = await session.scalar(select(Genre).limit(1))
        if exists:
            print("Данные уже существуют, пропуск...")
            return

        users = [
            User(
                email="f@f.f",
                hashed_password=hash_password("1"),
                role="user",
                is_superuser=False,
                is_verified=False,
            )
        ]
        genres = [Genre(title="Фантастика"), Genre(title="Фэнтези")]
        authors = [Author(name="Айзек Азимов"), Author(name="Ник Перумов")]

        books = [
            Book(title="Алмазный меч", authors=[authors[0]], genres=[genres[0]]),
            Book(title="Я, робот", authors=[authors[0]], genres=[genres[0]]),
            Book(title="Рождение магии", authors=[authors[1]], genres=[genres[1]]),
        ]
        session.add_all(genres + authors + users + books)
        await session.commit()
        print(
            f"Добавлено {len(genres)} жанров, {len(authors)} авторов, {len(users)} пользователей, {len(books)} книг"
        )


if __name__ == "__main__":
    asyncio.run(db_seed())
