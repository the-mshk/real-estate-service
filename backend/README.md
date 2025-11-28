# Backend - Сервис парсинга объявлений

Микросервисная архитектура для парсинга объявлений с Авито.

## 🏗 Архитектура

```
Client → FastAPI → RabbitMQ → Consumer → Selenium Grid → HTML в логах
```

### Компоненты

1. **FastAPI Service** - публичный API, принимает запросы
2. **RabbitMQ** - очередь сообщений для асинхронной обработки
3. **Selenium Grid** - кластер для запуска браузеров
4. **Consumer Service** - обработчик задач из очереди

## 🚀 Запуск

```bash
# Из корневой директории проекта
docker-compose up --build

# Запуск в фоне
docker-compose up -d

# Просмотр логов
docker logs -f consumer-service

# Остановка
docker-compose down
```

## 📡 API Endpoints

### POST /browse

Отправить URL на парсинг.

**Request**:
```bash
curl -X POST http://localhost:8000/browse \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.avito.ru/moskva/kvartiry/1-k._kvartira-123456789"}'
```

**Response**:
```json
{
  "status": "success",
  "message": "URL добавлен в очередь на обработку",
  "url": "https://www.avito.ru/moskva/kvartiry/1-k._kvartira-123456789"
}
```

### GET /health

Проверка здоровья сервиса.

**Response**:
```json
{
  "status": "healthy",
  "rabbitmq": "connected"
}
```

### GET /

Информация о сервисе.

## 🔒 Безопасность

### Открытые порты

- **8000** - FastAPI (публичный)
- **15672** - RabbitMQ Management UI (только для отладки, закрыть в production)

### Закрытые порты (только внутри Docker сети)

- **5672** - RabbitMQ AMQP
- **4444** - Selenium Hub
- **4442, 4443** - Selenium Event Bus

## 📊 Мониторинг

### RabbitMQ Management UI

```
http://localhost:15672
Логин: guest
Пароль: guest
```

Здесь можно:
- Посмотреть очереди
- Увидеть количество сообщений
- Мониторить производительность

### Логи

```bash
# FastAPI
docker logs -f fastapi-service

# Consumer
docker logs -f consumer-service

# RabbitMQ
docker logs -f rabbitmq

# Selenium Hub
docker logs -f selenium-hub
```

## ⚙️ Конфигурация

### Переменные окружения

Создайте `.env` файл:

```env
RABBITMQ_HOST=rabbitmq
RABBITMQ_PORT=5672
RABBITMQ_USER=guest
RABBITMQ_PASSWORD=guest
RABBITMQ_QUEUE=browse_queue

SELENIUM_HUB_HOST=selenium-hub
SELENIUM_HUB_PORT=4444
```

## 🔄 Масштабирование

### Горизонтальное масштабирование Consumer

Запустите несколько экземпляров consumer для параллельной обработки:

```bash
docker-compose up --scale consumer-service=3
```

RabbitMQ автоматически распределит задачи между consumer'ами.

## 🛠 Особенности реализации

### 1. Healthcheck для всех сервисов

Каждый сервис имеет healthcheck, что гарантирует правильный порядок запуска:

```yaml
healthcheck:
  test: ["CMD", "rabbitmq-diagnostics", "ping"]
  interval: 10s
  timeout: 5s
  retries: 5
```

### 2. Зависимости между сервисами

Consumer ждет готовности RabbitMQ и Selenium:

```yaml
depends_on:
  rabbitmq:
    condition: service_healthy
  selenium-hub:
    condition: service_healthy
```

### 3. Устойчивость к сбоям

- Автоматический retry подключения к RabbitMQ
- Graceful shutdown
- Persistent очередь (переживает перезапуск)
- Ручное подтверждение сообщений (manual ack)

### 4. Логирование

Все операции логируются:
- Получение запросов
- Отправка в очередь
- Обработка URL
- Ошибки

## 📝 Примеры использования

### Отправить URL на парсинг

```bash
curl -X POST http://localhost:8000/browse \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.avito.ru/moskva/kvartiry/1-k._kvartira_42m_1212_etazh-123456789"}'
```

### Посмотреть результат в логах

```bash
docker logs -f consumer-service
```

Вывод:
```
================================================================================
Начало обработки URL: https://www.avito.ru/...
================================================================================
Заголовок страницы: 1-к. квартира, 42 м², 12/12 эт.
Размер полученного HTML: 485234 символов
================================================================================
HTML СОДЕРЖИМОЕ СТРАНИЦЫ: https://www.avito.ru/...
================================================================================
<!DOCTYPE html>
<html>
...
```

## 🔍 Отладка

### Проверить статус контейнеров

```bash
docker-compose ps
```

### Проверить сеть

```bash
docker network inspect testtask_app-network
```

### Войти в контейнер

```bash
docker exec -it consumer-service bash
```

## 🚨 Troubleshooting

### Consumer не подключается к Selenium

Проверьте, что Selenium Hub запущен:
```bash
curl http://localhost:4444/wd/hub/status
```

### RabbitMQ не стартует

Проверьте логи:
```bash
docker logs rabbitmq
```

Возможно, нужно больше времени для старта - увеличьте `start_period` в healthcheck.

### FastAPI не видит RabbitMQ

Убедитесь, что RabbitMQ прошел healthcheck:
```bash
docker-compose ps rabbitmq
```

## 📚 Технологии

- **FastAPI** - современный веб-фреймворк для Python
- **RabbitMQ** - message broker для асинхронной обработки
- **Selenium Grid** - распределенная система для браузерной автоматизации
- **Pika** - Python клиент для RabbitMQ
- **Uvicorn** - ASGI сервер для FastAPI
- **Docker Compose** - оркестрация контейнеров
