from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.v1 import api_v1_router

app = FastAPI()

app.include_router(
    api_v1_router,
    prefix="/api/v1",
    # tags=["api_v1"],
)

# --- НАСТРОЙКА CORS ---
# Разрешаем запросы только с конкретного домена фронтенда
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",  # React dev server
        "http://localhost:5174",  # Vite dev server
        "http://127.0.0.1:5174",
        "http://localhost:5173",  # Vite dev server
        "http://127.0.0.1:5173",
        "http://localhost:80",  # Nginx в продакшене
        "https://your-domain.com",  # Ваш домен
    ],
    allow_credentials=True,  # Разрешить cookies/авторизацию
    allow_methods=["*"],  # Разрешить все методы (GET, POST, PUT, DELETE)
    allow_headers=["*"],  # Разрешить все заголовки
)


@app.get("/")
async def root():
    return {"message": "test"}
