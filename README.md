# Тестовое задание: Сервис объявлений о недвижимости

Полноценное Full Stack приложение, состоящее из двух частей:
- **Frontend**: React + TypeScript + Formik + Yup + Chakra UI
- **Backend**: FastAPI + RabbitMQ + Selenium Grid + Docker

## 📋 Содержание

- [Описание задания](#описание-задания)
- [Технологический стек](#технологический-стек)
- [Структура проекта](#структура-проекта)
- [Запуск проекта](#запуск-проекта)
- [Реализованные решения](#реализованные-решения)

---

## 📝 Описание задания

### Часть 1: Frontend (React + Formik + Yup)

**Задача 1**: Создать решение для автоматической привязки инпутов к Formik контексту
- ✅ Реализован хук `useFormikField`
- ✅ Протестировано на компонентах `Radio` и `CheckBox`
- ✅ Минимальный код для вставки новых полей

**Задача 2**: Построить форму объявления о недвижимости
- ✅ Все поля с валидацией через Formik + Yup
- ✅ Глобальные сообщения об ошибках
- ✅ Кастомное правило валидации `moreThanSumOfFields` (опционально)
- ✅ UI на базе Chakra UI

### Часть 2: Backend (FastAPI + RabbitMQ + Selenium)

**Задача**: Микросервисная архитектура для парсинга объявлений с Авито
- ✅ FastAPI сервис с эндпоинтом `POST /browse`
- ✅ RabbitMQ для управления очередями
- ✅ Selenium Grid кластер
- ✅ Consumer сервис для обработки задач
- ✅ Docker Compose с healthcheck
- ✅ Только порт 8000 открыт публично

---

## 🛠 Технологический стек

### Frontend
- React 18
- TypeScript
- Formik (управление формами)
- Yup (валидация)
- Chakra UI (компоненты)
- Vite (сборщик)

### Backend
- FastAPI (веб-фреймворк)
- RabbitMQ (очереди сообщений)
- Selenium Grid (браузерная автоматизация)
- Python 3.11
- Docker & Docker Compose

---

## 📁 Структура проекта

```
testtask/
├── frontend/                      # Frontend приложение
│   ├── src/
│   │   ├── components/           # React компоненты
│   │   │   ├── FormikRadio.tsx
│   │   │   ├── FormikCheckbox.tsx
│   │   │   ├── FormikInput.tsx
│   │   │   ├── FormikNumberInput.tsx
│   │   │   └── RealEstateForm.tsx
│   │   ├── hooks/                # Кастомные хуки
│   │   │   └── useFormikField.ts # Решение задачи 1
│   │   ├── validation/           # Схемы валидации
│   │   │   ├── schema.ts         # Yup схема
│   │   │   └── customRules.ts    # Кастомные правила
│   │   ├── i18n/                 # Интернационализация
│   │   │   └── validationMessages.ts
│   │   ├── types/                # TypeScript типы
│   │   │   └── RealEstateForm.ts
│   │   ├── App.tsx
│   │   └── main.tsx
│   ├── package.json
│   ├── tsconfig.json
│   └── vite.config.ts
│
├── backend/                       # Backend сервисы
│   ├── fastapi-service/          # Публичный API
│   │   ├── main.py
│   │   ├── config.py
│   │   ├── requirements.txt
│   │   └── Dockerfile
│   └── consumer-service/         # Обработчик задач
│       ├── consumer.py
│       ├── config.py
│       ├── requirements.txt
│       └── Dockerfile
│
├── docker-compose.yml             # Оркестрация всех сервисов
├── .env.example                   # Пример переменных окружения
├── .gitignore
└── README.md                      # Этот файл
```

---

## 🚀 Запуск проекта

### Предварительные требования

- Docker Desktop или Docker Engine (20.10+)
- Docker Compose (2.0+)
- Node.js 18+ и npm (для локальной разработки Frontend)

### Запуск Backend (Docker Compose)

1. **Клонируйте репозиторий**:
```bash
cd /home/mike/test/testtask
```

2. **Создайте файл `.env`** (опционально):
```bash
cp .env.example .env
```

3. **Запустите все сервисы**:
```bash
docker-compose up --build
```

Это запустит:
- **RabbitMQ** (порт 15672 - Management UI)
- **Selenium Hub** (внутренний, порт 4444)
- **Selenium Chrome Node** (внутренний)
- **FastAPI Service** (порт 8000 - публичный)
- **Consumer Service** (внутренний)

4. **Проверьте статус сервисов**:
```bash
# Healthcheck FastAPI
curl http://localhost:8000/health

# RabbitMQ Management UI
open http://localhost:15672
# Логин: guest, Пароль: guest
```

### Запуск Frontend (локально для разработки)

1. **Перейдите в директорию frontend**:
```bash
cd frontend
```

2. **Установите зависимости**:
```bash
npm install
```

3. **Запустите dev-сервер**:
```bash
npm run dev
```

4. **Откройте браузер**:
```
http://localhost:5173
```

### Тестирование Backend API

**Отправить URL на парсинг**:
```bash
curl -X POST http://localhost:8000/browse \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.avito.ru/moskva/kvartiry/1-k._kvartira_42m_1212_etazh-123456789"}'
```

**Проверить логи Consumer**:
```bash
docker logs -f consumer-service
```

Вы увидите HTML страницы в логах!

---

## 💡 Реализованные решения

### 1. Хук `useFormikField` для автоматической привязки к Formik

**Проблема**: Для каждого поля нужно прописывать обработчики событий (`onChange`, `onBlur`).

**Решение**: Кастомный хук, который автоматически подключается к Formik контексту:

```typescript
// Использование
const field = useFormikField('fieldName');

// Компонент автоматически получает все необходимые props
<Input {...field} />
```

**Преимущества**:
- Минимум кода для новых полей
- Автоматическая обработка ошибок
- Типобезопасность с TypeScript

### 2. Глобальные сообщения об ошибках Yup

**Требование**: Тексты ошибок для обязательных полей, min/max должны быть глобальными.

**Решение**: Использование `setLocale` из Yup:

```typescript
setLocale({
  mixed: {
    required: 'Поле обязательно для заполнения',
  },
  number: {
    min: ({ min }) => `Значение не может быть меньше ${min}`,
    max: ({ max }) => `Значение не может быть больше ${max}`,
  },
});
```

### 3. Кастомное правило валидации `moreThanSumOfFields`

**Требование** (опционально): Создать правило, проверяющее, что поле больше суммы других полей.

**Решение**:

```typescript
Yup.addMethod(Yup.number, 'moreThanSumOfFields', function(fields: string[]) {
  return this.test('moreThanSumOfFields', '', function(value) {
    const sum = fields.reduce((acc, field) => acc + (this.parent[field] || 0), 0);
    return value > sum;
  });
});

// Использование
square: Yup.number()
  .moreThanSumOfFields(['livingSquare', 'kitchenSquare'])
```

### 4. Микросервисная архитектура Backend

**Требования**:
- Публичный API принимает запросы
- Задачи отправляются в RabbitMQ
- Внутренний сервис обрабатывает через Selenium
- Только FastAPI доступен публично

**Решение**: Docker Compose с правильной сетевой изоляцией:

```yaml
# Только этот порт открыт наружу
fastapi-service:
  ports:
    - "8000:8000"

# Остальные сервисы только внутри сети
selenium-hub:
  expose:  # НЕ ports!
    - "4444"
```

### 5. Healthcheck и зависимости сервисов

**Требование**: Сервисы должны ждать готовности зависимостей.

**Решение**: Healthcheck для всех сервисов + `depends_on` с условием:

```yaml
consumer-service:
  depends_on:
    rabbitmq:
      condition: service_healthy
    selenium-hub:
      condition: service_healthy
```

---

## 📊 Диаграмма архитектуры Backend

```
┌─────────────────┐
│     Client      │
└────────┬────────┘
         │ HTTP POST /browse
         ▼
┌─────────────────┐
│  FastAPI Service│ (Публичный, порт 8000)
│   (Port 8000)   │
└────────┬────────┘
         │ Publish message
         ▼
┌─────────────────┐
│    RabbitMQ     │ (Внутренний)
│  (browse_queue) │
└────────┬────────┘
         │ Consume message
         ▼
┌─────────────────┐      ┌──────────────────┐
│ Consumer Service│─────▶│  Selenium Grid   │
│   (Internal)    │      │  Hub + Chrome    │
└─────────────────┘      └──────────────────┘
         │
         ▼
    [LOG] HTML Output
```

---

## 🧪 Проверка работы

### Frontend
1. Откройте форму в браузере
2. Попробуйте отправить пустую форму - увидите ошибки валидации
3. Заполните поле "Общая площадь" меньше суммы жилой и кухни - ошибка
4. Укажите этаж больше количества этажей - ошибка
5. Заполните корректно - форма отправится

### Backend
1. Отправьте POST запрос на `/browse` с URL Авито
2. Проверьте логи `docker logs -f consumer-service`
3. Вы увидите HTML страницы в логах

---

## 🔧 Масштабирование

Запустить несколько consumer'ов для обработки задач параллельно:

```bash
docker-compose up --scale consumer-service=3
```

---

## 📌 Важные особенности реализации

### Frontend
- ✅ TypeScript для типобезопасности
- ✅ Минимальный код благодаря `useFormikField`
- ✅ Переиспользуемые компоненты
- ✅ Глобальная конфигурация валидации
- ✅ Responsive дизайн с Chakra UI

### Backend
- ✅ Асинхронная обработка через очереди
- ✅ Отказоустойчивость (retry, healthcheck)
- ✅ Безопасность (только один публичный порт)
- ✅ Логирование всех операций
- ✅ Возможность горизонтального масштабирования

---

## 📝 Чек-лист выполненных требований

### Часть 1: Frontend
- ✅ Решение для привязки инпутов к Formik
- ✅ Минимальное количество кода
- ✅ TypeScript
- ✅ Протестировано на Radio и CheckBox
- ✅ Форма с валидацией Formik + Yup
- ✅ Все поля из задания
- ✅ Глобальные сообщения об ошибках
- ✅ Локальное сообщение для площади
- ✅ Кастомное правило `moreThanSumOfFields` (опционально)

### Часть 2: Backend
- ✅ FastAPI сервис с POST /browse
- ✅ Интеграция с RabbitMQ
- ✅ Selenium Grid кластер
- ✅ Consumer сервис с Selenium
- ✅ HTML в логах
- ✅ Только публичный сервис доступен извне
- ✅ Docker Compose файл
- ✅ Healthcheck для всех сервисов
- ✅ Зависимости сервисов настроены

---

## 🎯 Дальнейшие улучшения (не требовались)

- [ ] Unit-тесты для компонентов и хуков
- [ ] E2E тесты с Playwright
- [ ] CI/CD pipeline
- [ ] Мониторинг (Prometheus + Grafana)
- [ ] Сохранение результатов парсинга в БД
- [ ] API для получения результатов
- [ ] Frontend для просмотра результатов парсинга

---

## 👨‍💻 Автор

Тестовое задание выполнено для собеседования на позицию Full Stack разработчика.

## 📄 Лицензия

MIT
