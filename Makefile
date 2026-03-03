.PHONY: check-makefile_templates \
		init \
		check-uv \
		pre-deps \
		create-dirs\
		run

# Переменные
UV_INSTALL_SCRIPT := curl -LsSf https://astral.sh/uv/install.sh | sh

# Правило для проверки наличия шаблонов Makefile
check-makefile_templates:
	@echo "Проверка шаблонов Makefile..."
	@test -d makefile_templates || { \
		echo "Ошибка: директория 'makefile_templates/' не найдена"; \
		echo "  Создайте её и добавьте шаблоны файлов .gitignore и .dockerignore"; \
		exit 1; \
	}
	@test -f makefile_templates/gitignore.template || { \
		echo "Ошибка: файл 'makefile_templates/gitignore.template' не найден"; \
		exit 1; \
	}
	@test -f makefile_templates/dockerignore.template || { \
		echo "Ошибка: файл 'makefile_templates/dockerignore.template' не найден"; \
		exit 1; \
	}
	@echo "Все шаблоны найдены"

# Правило для проверки и установки uv
check-uv:
	@command -v uv >/dev/null 2>&1 || {\
		echo "Утилита uv не найдена. Начинается установка...";\
		$(UV_INSTALL_SCRIPT);\
		echo "Установка завершена";\
		}
# Установка первичных зависимостей для FastAPI
pre-deps:
	@echo "Установка первичных зависимостей для FastAPI..."
	@uv add --dev ruff
	@uv add \
	uvicorn[standard] \
	fastapi[standard] \
	pydantic[email] \
	sqlalchemy \
	alembic \
	asyncpg \
	python-dotenv \
	python-multipart
	@echo "Зависимости установлены"

# Создание базовой структуры проекта
create-dirs:
	@echo "→ Создание структуры проекта..."
	@mkdir -p \
		./app \
		./app/models \
		./app/routers \
		./app/utils
	@rm -f main.py
	@touch \
		.env \
		docker-compose.yml \
		./app/__init__.py \
		./app/main.py \
		./app/schemas.py \
		./app/database.py \
		./app/config.py \
		./app/models/__init__.py \
		./app/routers/__init__.py \
		./app/utils/__init__.py \
		./app/utils/mixins.py
	@cp ./makefile_templates/dockerignore.template .dockerignore
	@cp ./makefile_templates/gitignore.template .gitignore
	@echo "Структура проекта создана"

# Инициация проекта
init: check-makefile_templates check-uv
	@echo "Инициализация проекта..."
	@uv init --python 3.12
	@uv venv
	@echo "Проект инициализирован. Виртуальное окружение создано в .venv"
	@echo "Для активации выполните: source .venv/bin/activate"
	@echo "Или используйте uv run для запуска команд."
	@echo " "
	@$(MAKE) --no-print-directory pre-deps
	@$(MAKE) --no-print-directory create-dirs


# Запуск dev
run:
	@echo "→ Запуск сервера разработки..."
	@uv run uvicorn app.main:app --reload --port 8001