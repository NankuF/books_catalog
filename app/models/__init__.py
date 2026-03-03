from app.models.associations import authors_books, books_genres, books_tags

from .authors import Author
from .books import Book
from .genres import Genre
from .reviews import Review
from .tags import Tag
from .users import User

__all__ = ["Author", "Book", "Genre", "Review", "Tag", "User"]
