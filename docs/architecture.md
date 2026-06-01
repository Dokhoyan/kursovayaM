# Architecture

## Структура проекта

- `lib/main.py` — инициализация FastAPI, health endpoints, подключение роутеров
- `lib/core/` — настройки и константы
- `lib/infra/db/` — подключение к PostgreSQL, сессии SQLAlchemy
- `lib/domain/models/` — ORM-модели таблиц
- `lib/domain/schemas/` — Pydantic-схемы запросов/ответов
- `lib/repositories/` — CRUD-репозитории
- `lib/service/` — бизнес-логика (создание заказа)
- `lib/handlers/v1/` — HTTP endpoints `/api/v1/*`

## Модель данных

- `categories` (1:N) `products`
- `orders` (1:N) `order_items`
- `order_items` (N:1) `products`

## Принципы

- типизированные контракты API через Pydantic;
- слой бизнес-логики отделен от HTTP-слоя;
- единая обработка ошибок в handlers;
- OpenAPI генерируется автоматически из кода.
