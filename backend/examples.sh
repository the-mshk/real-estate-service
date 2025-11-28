#!/bin/bash

# Примеры запросов к API

# Цвета для вывода
GREEN='\033[0;32m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

echo -e "${GREEN}=== Примеры работы с API ===${NC}\n"

# 1. Проверка здоровья сервиса
echo -e "${BLUE}1. Проверка здоровья сервиса:${NC}"
curl -X GET http://localhost:8000/health
echo -e "\n"

# 2. Информация о сервисе
echo -e "${BLUE}2. Информация о сервисе:${NC}"
curl -X GET http://localhost:8000/
echo -e "\n"

# 3. Отправка URL на парсинг (пример с Авито)
echo -e "${BLUE}3. Отправка URL на парсинг:${NC}"
curl -X POST http://localhost:8000/browse \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.avito.ru/moskva/kvartiry/1-k._kvartira_42m_1212_etazh-2878453721"}'
echo -e "\n"

# 4. Отправка другого URL
echo -e "${BLUE}4. Отправка второго URL:${NC}"
curl -X POST http://localhost:8000/browse \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.avito.ru/sankt-peterburg/kvartiry/2-k._kvartira_55m_35_etazh-3456789012"}'
echo -e "\n"

# 5. Просмотр логов consumer
echo -e "${BLUE}5. Для просмотра результатов парсинга выполните:${NC}"
echo "docker logs -f consumer-service"
echo -e "\n"

echo -e "${GREEN}=== Готово! ===${NC}"
