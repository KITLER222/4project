# Практическая работа №4 — CRUD в FastAPI

## Структура проекта

```text
project/
├── main.py
├── models.py
├── products.json
└── requirements.txt
```

## Запуск

1. Откройте терминал в папке проекта.
2. Установите зависимости:

   ```bash
   python -m pip install -r requirements.txt
   ```

3. Запустите сервер:

   ```bash
   uvicorn main:app --reload
   ```

4. Откройте Swagger: http://127.0.0.1:8000/docs

## Эндпоинты

- `GET /products` — посмотреть все товары.
- `POST /products` — добавить товар (HTTP 201).
- `PUT /products/{product_id}` — полностью заменить товар.
- `PATCH /products/{product_id}` — изменить только переданные поля.
- `DELETE /products/{product_id}` — удалить товар.

Для отсутствующего ID операции PUT, PATCH и DELETE возвращают HTTP 404.

## Пример тела POST / PUT

```json
{
  "name": "Keyboard",
  "price": 59.9,
  "description": "Mechanical keyboard",
  "manufacturer": {
    "name": "Key Maker",
    "country": "Germany"
  }
}
```

## Пример тела PATCH

```json
{
  "price": 64.9
}
```

После POST, PUT, PATCH и DELETE изменения автоматически сохраняются в `products.json`.

## Что приложить к сдаче

Сделайте собственные скриншоты в Swagger:
1. Успешный POST (201).
2. Успешный PUT.
3. Успешный PATCH.
4. Успешный DELETE.
5. Содержимое `products.json` после изменений.

Скриншоты нужно сделать после запуска проекта на вашем компьютере — готовые скриншоты из этого архива не имитируют реальную проверку.
