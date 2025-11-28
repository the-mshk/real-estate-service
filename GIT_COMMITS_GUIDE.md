# Рекомендации по Git коммитам

Как указано в задании, необходимо "дробить по коммитам". Вот рекомендуемая структура коммитов для этого проекта:

## Frontend коммиты

```bash
# 1. Инициализация проекта
git add frontend/package.json frontend/tsconfig.json frontend/vite.config.ts frontend/index.html
git commit -m "feat: инициализация React + TypeScript проекта"

# 2. Создание базовых типов
git add frontend/src/types/
git commit -m "feat: добавление TypeScript типов для формы"

# 3. Хук useFormikField (решение задачи 1)
git add frontend/src/hooks/useFormikField.ts
git commit -m "feat: реализация хука useFormikField для автоматической привязки к Formik"

# 4. Компоненты Radio и CheckBox (демонстрация задачи 1)
git add frontend/src/components/FormikRadio.tsx frontend/src/components/FormikCheckbox.tsx
git commit -m "feat: реализация FormikRadio и FormikCheckbox с минимальным кодом"

# 5. Остальные компоненты формы
git add frontend/src/components/FormikInput.tsx frontend/src/components/FormikNumberInput.tsx
git commit -m "feat: добавление компонентов FormikInput и FormikNumberInput"

# 6. Глобальные сообщения валидации
git add frontend/src/i18n/validationMessages.ts
git commit -m "feat: настройка глобальных сообщений об ошибках для Yup"

# 7. Кастомное правило валидации
git add frontend/src/validation/customRules.ts
git commit -m "feat: реализация кастомного правила moreThanSumOfFields для Yup"

# 8. Схема валидации
git add frontend/src/validation/schema.ts
git commit -m "feat: создание схемы валидации с всеми правилами из ТЗ"

# 9. Главная форма
git add frontend/src/components/RealEstateForm.tsx
git commit -m "feat: реализация главной формы объявления о недвижимости"

# 10. Главный компонент приложения
git add frontend/src/App.tsx frontend/src/main.tsx
git commit -m "feat: настройка главного компонента приложения с Chakra UI"

# 11. README для frontend
git add frontend/README.md
git commit -m "docs: добавление документации для frontend части"
```

## Backend коммиты

```bash
# 1. FastAPI сервис - структура
git add backend/fastapi-service/requirements.txt backend/fastapi-service/Dockerfile
git commit -m "feat: инициализация FastAPI сервиса"

# 2. FastAPI - конфигурация
git add backend/fastapi-service/config.py
git commit -m "feat: добавление конфигурации для FastAPI сервиса"

# 3. FastAPI - основной код
git add backend/fastapi-service/main.py
git commit -m "feat: реализация эндпоинта /browse и интеграции с RabbitMQ"

# 4. Consumer сервис - структура
git add backend/consumer-service/requirements.txt backend/consumer-service/Dockerfile
git commit -m "feat: инициализация Consumer сервиса"

# 5. Consumer - конфигурация
git add backend/consumer-service/config.py
git commit -m "feat: добавление конфигурации для Consumer сервиса"

# 6. Consumer - основной код
git add backend/consumer-service/consumer.py
git commit -m "feat: реализация consumer с Selenium для парсинга страниц"

# 7. Docker Compose
git add docker-compose.yml
git commit -m "feat: настройка Docker Compose с healthcheck и зависимостями"

# 8. Backend документация
git add backend/README.md backend/examples.sh
git commit -m "docs: добавление документации и примеров для backend"
```

## Общие коммиты

```bash
# 1. Конфигурационные файлы
git add .gitignore .env.example
git commit -m "chore: добавление .gitignore и .env.example"

# 2. Главный README
git add README.md
git commit -m "docs: добавление главного README с полной документацией проекта"

# 3. Гайд по коммитам (этот файл)
git add GIT_COMMITS_GUIDE.md
git commit -m "docs: добавление руководства по структуре git коммитов"
```

## Типы коммитов (Conventional Commits)

- `feat:` - новая функциональность
- `fix:` - исправление бага
- `docs:` - изменения в документации
- `style:` - форматирование, пропущенные точки с запятой и т.д.
- `refactor:` - рефакторинг кода
- `test:` - добавление тестов
- `chore:` - обновление зависимостей, конфигурации и т.д.

## Альтернативный подход (более крупные коммиты)

Если предпочитаете более крупные, но логичные коммиты:

```bash
# Frontend
git add frontend/
git commit -m "feat(frontend): реализация формы с Formik и кастомным хуком useFormikField

- Создан хук useFormikField для минимизации кода (задача 1)
- Реализованы компоненты Radio и CheckBox (тестирование задачи 1)
- Добавлена форма объявления со всеми полями из ТЗ (задача 2)
- Настроены глобальные сообщения об ошибках Yup
- Реализовано кастомное правило moreThanSumOfFields"

# Backend
git add backend/ docker-compose.yml
git commit -m "feat(backend): микросервисная архитектура с FastAPI, RabbitMQ и Selenium

- FastAPI сервис с эндпоинтом POST /browse
- Интеграция с RabbitMQ для асинхронной обработки
- Consumer сервис с Selenium Grid
- Docker Compose с healthcheck и зависимостями
- Только порт 8000 открыт публично"

# Документация
git add README.md frontend/README.md backend/README.md GIT_COMMITS_GUIDE.md
git commit -m "docs: добавление полной документации проекта"

# Конфигурация
git add .gitignore .env.example backend/examples.sh
git commit -m "chore: добавление конфигурационных файлов и примеров"
```

## Рекомендации

1. **Используйте осмысленные сообщения** - понятно, что было сделано и зачем
2. **Один коммит = одна логическая единица работы**
3. **Не смешивайте frontend и backend** в одном коммите (если возможно)
4. **Документацию** можно коммитить отдельно или вместе с кодом
5. **Следуйте Conventional Commits** для лучшей читаемости истории

## Инициализация Git репозитория

```bash
# Если еще не инициализирован
cd /home/mike/test/testtask
git init
git add .
git commit -m "feat: initial commit - полная реализация тестового задания

Frontend:
- React + TypeScript + Formik + Yup
- Хук useFormikField для минимизации кода
- Форма объявления о недвижимости
- Глобальные сообщения валидации
- Кастомное правило moreThanSumOfFields

Backend:
- FastAPI сервис с /browse эндпоинтом
- RabbitMQ для управления очередями
- Selenium Grid для парсинга
- Consumer сервис
- Docker Compose с healthcheck"
```

Или можно разбить на логичные коммиты согласно структуре выше.
