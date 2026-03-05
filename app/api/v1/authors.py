from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import PositiveInt
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.database import get_async_session
from app.models.authors import Author
from app.schemas.authors import AuthorCreateDTO, AuthorDTO, AuthorUpdateDTO
from app.schemas.books import BookDTO, BookShortDTO

router = APIRouter(prefix="/authors", tags=["authors"])

AUTHOR_NOT_FOUND = "Author not found or inactive."


@router.post("/", response_model=AuthorDTO, status_code=status.HTTP_201_CREATED)
async def create_author(
    payload: AuthorCreateDTO,
    session: AsyncSession = Depends(get_async_session),
):
    """
    Создать автора.
    Используется для отображения формы создания автора.
    """
    author = Author(**payload.model_dump())
    session.add(author)
    await session.commit()
    return author


# @router.patch("/{author_id}", response_model=AuthorDTO, status_code=status.HTTP_200_OK)
# async def update_author(
#     author_id: PositiveInt,
#     payload: AuthorUpdateDTO,
#     session: AsyncSession = Depends(get_async_session),
# ):
#     """
#     Обновить автора.
#     """
#     author = await session.scalar(select(Author).where(Author.is_active, Author.id == author_id))
#     if not author:
#         raise HTTPException(status.HTTP_404_NOT_FOUND, AUTHOR_NOT_FOUND)

#     for key, value in payload.model_dump(exclude_unset=True).items():
#         setattr(author, key, value)

#     await session.commit()
#     await session.refresh(author)
#     return author


@router.get("/{author_id}", response_model=AuthorDTO, status_code=status.HTTP_200_OK)
async def get_author(
    author_id: PositiveInt,
    session: AsyncSession = Depends(get_async_session),
):
    """
    Посмотреть автора.
    Использовать для перехода на страницу автора.
    """
    author = await session.scalar(select(Author).where(Author.is_active, Author.id == author_id))
    if not author:
        raise HTTPException(status.HTTP_404_NOT_FOUND, AUTHOR_NOT_FOUND)

    return author


# TODO Используй кэш для GET запроса книг, тк книги у автора меняются редко
@router.get("/{author_id}/books", response_model=list[BookShortDTO], status_code=status.HTTP_200_OK)
async def get_author_books(
    author_id: PositiveInt,
    session: AsyncSession = Depends(get_async_session),
):
    """
    Получить список книг написанных автором.
    Использовать для подгрузки списка книг на странице автора.
    """
    author = await session.scalar(
        select(Author)
        .where(Author.is_active, Author.id == author_id)
        .options(selectinload(Author.books))
    )
    if not author:
        raise HTTPException(status.HTTP_404_NOT_FOUND, AUTHOR_NOT_FOUND)

    # BUG нужна пагинация
    # BUG N+1 - selectinload если книг меньше 1000?
    books = author.books
    return books


@router.get("/", response_model=list[AuthorDTO], status_code=status.HTTP_200_OK)
async def get_authors(
    session: AsyncSession = Depends(get_async_session),
):
    """
    Получить список всех авторов.
    Может пригодиться для поиска по авторам.
    """
    # BUG нужна пагинация
    authors = (await session.scalars(select(Author).where(Author.is_active))).all()

    return authors


@router.delete("/{author_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_author(
    author_id: PositiveInt,
    session: AsyncSession = Depends(get_async_session),
):
    """
    Удалить автора.
    """
    author = await session.scalar(select(Author).where(Author.is_active, Author.id == author_id))
    if not author:
        raise HTTPException(status.HTTP_404_NOT_FOUND, AUTHOR_NOT_FOUND)

    author.is_active = False
    await session.commit()
