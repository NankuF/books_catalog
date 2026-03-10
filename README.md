# Хранилище книг

## Сущности
Пользователь:
- регистрация (register, create_profile)
- вход в систему (login)
- выход из системы (logout)
- редактирование своего профиля (update_profile)
- просмотр своего/чужого профиля (get_profile)
- деактивация своего профиля (delete_profile)
- просмотр книжной карточки (get_book_detail)
- постраничное чтение книги (read_book)
- скачивание книги (download_book) (зарегистрированный)
- добавить книгу в избранное (зарегистрированный)
- отметить книгу прочитанной (зарегистрированный)

Администратор(Пользователь):
- просмотр книжной карточки (get_book_detail)
- добавление книжной карточки (create_book_detail)
- редактирование книжной карточки (update_book_detail)
- деактивация книжной карточки (delete_book_detail)
- добавление книги (upload_book)
- удаление книги (delete_book)

Пользователь - User:
- id
- email
- hashed_password
- role
- is_active
- created_at
- updated_at


Автор - Author:
- id
- slug - для url (необязательно)
- name
- description
- is_active
- books (m-2-m)

Книга - Book:
- id
- slug - для url (необязательно)
- title
- description
- filepath (pdf, fb2)
- cерия
- authors (m-2-m) Author
- genres: (m-2-m) Genre
- tags: (m-2-m) Tag
- is_active
- created_at
- updated_at

Отзыв - Review (аля комментарий к книге):
- id
- user_id
- book_id
- is_active
- message: String(1000)

Жанр - Genre- детективы, фантастика и тд:
- id
- slug - для url (необязательно)
- title
- is_active
- books (m-2-m)

Тэг - Tag - хит года, новинка, топ 2026, бестселлер:
- id
- title
- is_active
- books (m-2-m)

Поиск:
- найти автора
- найти книгу по названию
- поиск по тегу (лучшие 2026, хит года, самый скачиваемый)
- поиск по жанру (детектив, фантастика)

Что можно улучшить:
- offset-based пагинацию заменить на курсорную. (для больших объемов)