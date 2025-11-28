# 🚀 Быстрый старт

## Backend уже запущен! ✅

Ваши сервисы работают:
- ✅ FastAPI: http://localhost:8000
- ✅ RabbitMQ: http://localhost:15672
- ✅ Consumer + Selenium Grid

---

## 🧪 Протестировать Backend:

### Вариант 1: Автоматический тест
```bash
./test-backend.sh
```
Этот скрипт проверит все сервисы и отправит тестовый URL на парсинг.

### Вариант 2: Ручные команды

**1. Проверить здоровье сервиса:**
```bash
curl http://localhost:8000/health
```

**2. Отправить URL на парсинг:**
```bash
curl -X POST http://localhost:8000/browse \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.avito.ru/moskva/kvartiry/test-123"}'
```

**3. Посмотреть результат в логах:**
```bash
sudo docker logs -f consumer-service
```
Вы увидите HTML страницы в логах!

---

## 🌐 Веб-интерфейсы (откройте в браузере Windows):

### RabbitMQ Management UI
```
http://localhost:15672
```
- Логин: `guest`
- Пароль: `guest`

Здесь можно увидеть:
- Очереди сообщений
- Количество задач
- Статистику

### FastAPI Swagger UI
```
http://localhost:8000/docs
```
Интерактивная документация API - можно тестировать запросы прямо из браузера!

---

## 📱 Frontend (еще не запущен):

### Установить зависимости:
```bash
cd frontend
npm install
```

### Запустить dev-сервер:
```bash
npm run dev
```

### Открыть в браузере:
```
http://localhost:5173
```

---

## 🐳 Управление Docker:

### Посмотреть статус контейнеров:
```bash
sudo docker ps
```

### Посмотреть логи:
```bash
# FastAPI
sudo docker logs -f fastapi-service

# Consumer (парсинг)
sudo docker logs -f consumer-service

# RabbitMQ
sudo docker logs -f rabbitmq

# Selenium Hub
sudo docker logs -f selenium-hub
```

### Перезапустить сервисы:
```bash
sudo docker-compose restart
```

### Остановить все:
```bash
sudo docker-compose down
```

### Запустить заново:
```bash
sudo docker-compose up -d
```

### Масштабировать Consumer (несколько параллельных):
```bash
sudo docker-compose up -d --scale consumer-service=3
```

---

## 📊 Проверка работы:

### 1. Отправьте несколько URL:
```bash
# URL 1
curl -X POST http://localhost:8000/browse \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.avito.ru/moskva/kvartiry/1-k_kvartira-123"}'

# URL 2
curl -X POST http://localhost:8000/browse \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.avito.ru/sankt-peterburg/doma_dachi_kottedzhi/dom-456"}'

# URL 3
curl -X POST http://localhost:8000/browse \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.google.com"}'
```

### 2. Посмотрите логи:
```bash
sudo docker logs -f consumer-service
```

Вы увидите:
```
================================================================================
Начало обработки URL: https://www.avito.ru/...
================================================================================
Заголовок страницы: 1-к. квартира, 42 м²
Размер полученного HTML: 485234 символов
================================================================================
HTML СОДЕРЖИМОЕ СТРАНИЦЫ: https://www.avito.ru/...
================================================================================
<!DOCTYPE html>
<html>
...
```

### 3. Проверьте очередь в RabbitMQ UI:
Откройте http://localhost:15672 в браузере Windows, войдите (guest/guest), перейдите в Queues → browse_queue

---

## 🎯 Примеры задач:

### Парсинг реального объявления Авито:
```bash
curl -X POST http://localhost:8000/browse \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.avito.ru/moskva/kvartiry/1-k._kvartira_42m_1212_etazh-2878453721"}'
```

### Парсинг нескольких URL подряд:
```bash
for i in {1..5}; do
  curl -X POST http://localhost:8000/browse \
    -H "Content-Type: application/json" \
    -d "{\"url\": \"https://www.avito.ru/moskva/kvartiry/test-$i\"}"
  echo ""
done
```

---

## ❓ Troubleshooting:

### Consumer не обрабатывает задачи?
```bash
# Проверьте логи Consumer
sudo docker logs consumer-service

# Проверьте статус Selenium Hub
curl http://localhost:4444/wd/hub/status
```

### RabbitMQ не доступен?
```bash
# Проверьте статус
sudo docker logs rabbitmq

# Перезапустите
sudo docker-compose restart rabbitmq
```

### Порт 8000 занят?
```bash
# Найдите процесс
sudo lsof -i :8000

# Или измените порт в docker-compose.yml
ports:
  - "8080:8000"  # Изменить на 8080
```

---

## 📚 Что дальше?

1. ✅ **Backend работает** - можете тестировать API
2. 🔄 **Frontend** - установите зависимости и запустите: `cd frontend && npm install && npm run dev`
3. 📖 **Изучите документацию** - [README.md](README.md)
4. 🐙 **Загрузите на GitHub** - следуйте [GIT_COMMITS_GUIDE.md](GIT_COMMITS_GUIDE.md)

---

## 🎉 Поздравляю!

Микросервисная архитектура запущена и работает!

```
Client → FastAPI → RabbitMQ → Consumer → Selenium → HTML в логах
           ✅         ✅          ✅          ✅
```
