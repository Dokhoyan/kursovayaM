# Runbook

## Локальный запуск

```bash
cp .env.example .env
docker compose up --build
```

## Проверка после старта

```bash
curl http://localhost:8000/livez
curl http://localhost:8000/readyz
```

## Проверка документации

- `http://localhost:8000/docs`
- `http://localhost:8000/redoc`
- `http://localhost:8000/openapi.json`

## Troubleshooting

1. `Connection refused` на `:8000`:
   - сервис `api` не запущен; проверить `docker compose ps`.
2. `readyz` вернул ошибку:
   - проверить `db` контейнер и переменные подключения в `.env`.
3. `redoc` не отображается:
   - проверить доступ к CDN в сети; если блокируется, использовать локальный bundle ReDoc.
