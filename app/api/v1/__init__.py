from fastapi import APIRouter

from app.api.v1 import authors, books, genres, users

api_v1_router = APIRouter()

api_v1_router.include_router(users.router)
api_v1_router.include_router(authors.router)
api_v1_router.include_router(genres.router)
api_v1_router.include_router(books.router)
