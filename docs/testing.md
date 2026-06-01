# Testing (curl)

## 1. Создать категорию

```bash
curl -X POST http://localhost:8000/api/v1/categories/ \
  -H "Content-Type: application/json" \
  -d '{"name":"Electronics","description":"Devices"}'
```

## 2. Создать товар

```bash
curl -X POST http://localhost:8000/api/v1/products/ \
  -H "Content-Type: application/json" \
  -d '{"name":"Wireless Mouse","description":"2.4G","price":1299.99,"stock":25,"category_id":1}'
```

## 3. Создать заказ

```bash
curl -X POST http://localhost:8000/api/v1/orders/ \
  -H "Content-Type: application/json" \
  -d '{"customer_email":"buyer@example.com","items":[{"product_id":1,"quantity":2}]}'
```

## 4. Изменить статус заказа

```bash
curl -X PATCH http://localhost:8000/api/v1/orders/1/status \
  -H "Content-Type: application/json" \
  -d '{"status":"paid"}'
```

## 5. Получить список заказов

```bash
curl http://localhost:8000/api/v1/orders/
```
