# API

## Документация

- Swagger UI: `GET /docs`
- ReDoc: `GET /redoc`
- OpenAPI JSON: `GET /openapi.json`

## Health

- `GET /livez` — liveness probe
- `GET /readyz` — readiness probe (проверка соединения с БД)

## Categories

- `POST /api/v1/categories/`
- `GET /api/v1/categories/`
- `GET /api/v1/categories/{category_id}`
- `PUT /api/v1/categories/{category_id}`
- `DELETE /api/v1/categories/{category_id}`

## Products

- `POST /api/v1/products/`
- `GET /api/v1/products/`
- `GET /api/v1/products/{product_id}`
- `PUT /api/v1/products/{product_id}`
- `DELETE /api/v1/products/{product_id}`

## Orders

- `POST /api/v1/orders/`
- `GET /api/v1/orders/`
- `GET /api/v1/orders/{order_id}`
- `PATCH /api/v1/orders/{order_id}/status`
- `DELETE /api/v1/orders/{order_id}`

## Коды ошибок

- `400` — бизнес-ошибка (например, недостаточно остатка)
- `404` — сущность не найдена
- `409` — конфликт уникальности
- `422` — ошибка валидации входных данных
