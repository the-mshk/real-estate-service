#!/bin/bash

# Скрипт для тестирования Backend

echo "========================================="
echo "  Тестирование Backend сервисов"
echo "========================================="
echo ""

# Цвета
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# 1. Проверка статуса контейнеров
echo -e "${BLUE}1. Статус Docker контейнеров:${NC}"
sudo docker ps --format "table {{.Names}}\t{{.Status}}\t{{.Ports}}"
echo ""

# 2. Healthcheck FastAPI
echo -e "${BLUE}2. Healthcheck FastAPI:${NC}"
curl -s http://localhost:8000/health | python3 -m json.tool
echo ""
echo ""

# 3. Информация о сервисе
echo -e "${BLUE}3. Информация о сервисе:${NC}"
curl -s http://localhost:8000/ | python3 -m json.tool
echo ""
echo ""

# 4. Отправка тестового URL
echo -e "${BLUE}4. Отправка тестового URL на парсинг:${NC}"
RESPONSE=$(curl -s -X POST http://localhost:8000/browse \
  -H "Content-Type: application/json" \
  -d "{\"url\": \"https://www.avito.ru/moskva/kvartiry/test-123456\"}")

echo "$RESPONSE" | python3 -m json.tool
echo ""
echo ""

# 5. Ожидание обработки
echo -e "${YELLOW}Ожидание 3 секунды для обработки...${NC}"
sleep 3
echo ""

# 6. Логи Consumer
echo -e "${BLUE}5. Последние 50 строк логов Consumer (HTML будет здесь):${NC}"
echo "========================================="
sudo docker logs --tail 50 consumer-service
echo "========================================="
echo ""

# 7. Полезные команды
echo -e "${GREEN}=========================================${NC}"
echo -e "${GREEN}  Полезные команды:${NC}"
echo -e "${GREEN}=========================================${NC}"
echo ""
echo "Следить за логами Consumer в реальном времени:"
echo "  sudo docker logs -f consumer-service"
echo ""
echo "Просмотреть все контейнеры:"
echo "  sudo docker ps"
echo ""
echo "RabbitMQ Management UI (открыть в браузере Windows):"
echo "  http://localhost:15672"
echo "  Логин: guest, Пароль: guest"
echo ""
echo "FastAPI Swagger UI (открыть в браузере Windows):"
echo "  http://localhost:8000/docs"
echo ""
echo "Остановить все сервисы:"
echo "  sudo docker-compose down"
echo ""
echo "Перезапустить все сервисы:"
echo "  sudo docker-compose restart"
echo ""
