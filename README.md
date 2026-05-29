
Микросервис для асинхронной обработки платежей с использованием **DDD**, **Outbox pattern** и **event-driven архитектуры**.

---

## 🧠 Архитектура

Проект построен по принципам:

* Domain-Driven Design (DDD)
* Clean Architecture
* Event-driven architecture

### Слои:

```
src/
├── domain/          # бизнес-логика
├── application/     # use cases
├── infrastructure/  # БД, RabbitMQ, внешние сервисы
└── presentation/    # API и consumer
```

---

## 🔄 Поток обработки платежа

```
Client → API → DB (payments + outbox)
                  ↓
          Outbox Publisher
                  ↓
             RabbitMQ
                  ↓
              Consumer
                  ↓
        Payment processing
                  ↓
             Webhook
```


## 🐳 Запуск через Docker

```bash
docker-compose up --build
```

---

## 🌐 API

### 🔐 Аутентификация

Все запросы требуют header:

```
X-API-Key: super-secret-key
```

---

### ➕ Создание платежа

```
POST /api/v1/payments
```

Headers:

```
Idempotency-Key: <unique_key>
X-API-Key: super-secret-key
```

Body:

```json
{
  "amount": 100,
  "currency": "USD",
  "description": "test payment",
  "metadata": {},
  "webhook_url": "http://example.com/webhook"
}
```

Response:

```json
{
  "id": "uuid",
  "status": "pending",
  "created_at": "..."
}
```

---

### 🔍 Получение платежа

```
GET /api/v1/payments/{payment_id}
```


## 🐇 Очереди RabbitMQ

* `payments.new` — основная очередь
* `payments.dlq` — dead letter queue

