# TechnoMarket Service API (FastAPI + PostgreSQL)

Курсовой проект в формате Python-сервиса: структура и подход похожи на production-сервисы,
но без использования внутренних библиотек Avito.

Требования курсовой сохранены:
- FastAPI
- Pydantic + строгая валидация
- автодокументация OpenAPI/Swagger + ReDoc
- PostgreSQL (поднимается через Docker Compose)

## Архитектура

```text
.
├── lib
│   ├── handlers
│   │   ├── dependencies.py
│   │   ├── errors.py
│   │   └── v1
│   │       ├── categories.py
│   │       ├── products.py
│   │       ├── orders.py
│   │       └── router.py
│   ├── core
│   │   ├── config.py
│   │   └── constants.py
│   ├── domain
│   │   ├── models
│   │   └── schemas
│   ├── repositories
│   ├── service
│   ├── infra
│   │   └── db
│   └── main.py
├── docker-compose.yml
├── Dockerfile
├── main.py
└── requirements.txt
```

## Запуск

```bash
cp .env.example .env
docker compose up --build
```

Проверка:
- `GET http://localhost:8000/livez`
- `GET http://localhost:8000/readyz`

## Документация API

- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`
- OpenAPI JSON: `http://localhost:8000/openapi.json`
- Project docs: `./docs/README.md`

## Примечание

Используется похожая на Avito service-структура (`lib/...`), но без внутренних Avito-фреймворков и клиентов.
