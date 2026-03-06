import asyncio
import random
from faker import Faker
from sqlalchemy import select, func

from app.auth import hash_password
from app.database import async_session_maker
from app.models import Author, Book, Genre, User, Review, Tag


async def db_seed():
    """
    Основной асинхронный метод для наполнения базы данных тестовыми данными.
    """
    # Инициализация генератора с русской локалью
    fake = Faker("ru_RU")
    # Дополнительный генератор для английских имен/названий при необходимости
    fake_en = Faker("en_US")

    async with async_session_maker() as session:
        # Проверка наличия существующих данных
        exists = await session.scalar(select(Genre).limit(1))
        if exists:
            print("Данные уже существуют, пропуск инициализации...")
            return

        print("Начало наполнения базы данных...")

        # ---------------------------------------------------------------------
        # 1. Пользователи (10 шт)
        # ---------------------------------------------------------------------
        users = []
        for _ in range(10):
            user = User(
                email=fake.email(),
                hashed_password=hash_password("password123"),
                role="user",
                is_superuser=False,
                is_verified=True,
            )
            users.append(user)

        # Добавление основного администратора
        users.append(
            User(
                email="admin@example.com",
                hashed_password=hash_password("admin"),
                role="admin",
                is_superuser=True,
                is_verified=True,
            )
        )

        # ---------------------------------------------------------------------
        # 2. Жанры (5 шт)
        # ---------------------------------------------------------------------
        genre_titles = ["Фантастика", "Фэнтези", "Детектив", "Романтика", "Ужасы"]
        genres = [Genre(title=title) for title in genre_titles]

        # ---------------------------------------------------------------------
        # 3. Авторы (10 шт)
        # ---------------------------------------------------------------------
        authors = []
        for _ in range(10):
            # Генерация ФИО автора
            full_name = f"{fake.first_name_male()} {fake.last_name_male()}"
            # Генерация реалистичного описания биографии
            description = fake.text(max_nb_chars=200)

            author = Author(name=full_name, description=description)
            authors.append(author)

        # ---------------------------------------------------------------------
        # 4. Теги (10 шт)
        # ---------------------------------------------------------------------
        tag_titles = [
            "бестселлер",
            "топ 2026",
            "новинка",
            "выбор редакции",
            "хит продаж",
            "классика",
            "экранизация",
            "серия",
            "лауреат премии",
            "рекомендуем",
        ]
        tags = [Tag(title=title) for title in tag_titles]

        # Сохранение базовых сущностей и получение ID
        session.add_all(users + genres + authors + tags)
        await session.flush()

        print(
            f"Создано: {len(users)} пользователей, {len(genres)} жанров, "
            f"{len(authors)} авторов, {len(tags)} тегов."
        )

        # ---------------------------------------------------------------------
        # 5. Книги (500 шт, по 100 на жанр)
        # ---------------------------------------------------------------------
        books = []
        book_suffixes = ["Хроники", "История", "Тайна", "Легенда", "Сага", "Эпопея"]

        book_id_counter = 0
        for genre in genres:
            for i in range(100):
                # Генерация названия книги
                title_word = random.choice(book_suffixes)
                book_title = f"{fake.word().title()} {title_word} {genre.title}"

                # Случайные авторы (1-3 автора на книгу)
                book_authors = random.sample(authors, random.randint(1, 3))

                # Случайные теги (0-3 тега на книгу)
                book_tags = random.sample(tags, random.randint(0, 3))

                # Генерация описания книги
                description = fake.text(max_nb_chars=500)

                # Генерация пути к файлу
                filepath = f"/books/{genre.title.lower()}/{fake.slug()}.fb2"

                # Название серии
                series_name = f"Серия '{genre.title}' #{i // 10 + 1}"

                book = Book(
                    title=book_title,
                    description=description,
                    filepath=filepath,
                    series=series_name,
                    authors=book_authors,
                    genres=[genre],
                    tags=book_tags,
                )
                books.append(book)
                book_id_counter += 1

        session.add_all(books)
        await session.flush()

        print(f"Создано {len(books)} книг.")

        # ---------------------------------------------------------------------
        # 6. Отзывы (по 10 на книгу = 5000 отзывов)
        # ---------------------------------------------------------------------
        reviews = []

        # Шаблоны для более реалистичных отзывов
        review_templates = [
            "Отличная книга, рекомендую! {sentence}",
            "Сюжет затягивает с первых страниц. {sentence}",
            "Неплохо, но концовка скомкана. {sentence}",
            "Лучшее произведение автора за последнее время. {sentence}",
            "Читать обязательно всем поклонникам жанра. {sentence}",
            "Среднее произведение, ничего особенного. {sentence}",
            "Потрясающий мир и глубокие персонажи. {sentence}",
            "Не понравилось, слишком затянуто. {sentence}",
            "Бестселлер не зря получил такое название. {sentence}",
            "Жду продолжения серии! {sentence}",
        ]

        for book in books:
            for _ in range(10):
                # Случайный пользователь
                user = random.choice(users)

                # Генерация текста отзыва на основе шаблона
                template = random.choice(review_templates)
                message = template.format(sentence=fake.sentence())

                # Генерация рейтинга с нормальным распределением (чаще 4-5)
                rating = random.choices(
                    population=[1, 2, 3, 4, 5], weights=[5, 10, 20, 35, 30], k=1
                )[0]

                review = Review(message=message, rating=rating, user=user, book=book)
                reviews.append(review)

        session.add_all(reviews)

        print(f"Сформировано {len(reviews)} отзывов. Выполняется коммит...")
        await session.commit()

        print(
            f"\nНаполнение завершено успешно.\n"
            f"Итого:\n"
            f"  - Пользователей: {len(users)}\n"
            f"  - Жанров: {len(genres)}\n"
            f"  - Авторов: {len(authors)}\n"
            f"  - Тегов: {len(tags)}\n"
            f"  - Книг: {len(books)}\n"
            f"  - Отзывов: {len(reviews)}"
        )


if __name__ == "__main__":
    asyncio.run(db_seed())
