"""
FastAPI сервис для приема запросов на парсинг объявлений с Авито.
Принимает URL, отправляет задачу в RabbitMQ очередь.
"""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, HttpUrl
import pika
import json
import logging
from config import settings

# Настройка логирования
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="Real Estate Browser Service",
    description="Сервис для парсинга объявлений о недвижимости с Авито",
    version="1.0.0"
)


class BrowseRequest(BaseModel):
    """Модель запроса с URL для парсинга"""
    url: HttpUrl


class BrowseResponse(BaseModel):
    """Модель ответа"""
    status: str
    message: str
    url: str


def get_rabbitmq_connection():
    """Создает подключение к RabbitMQ"""
    credentials = pika.PlainCredentials(
        settings.RABBITMQ_USER,
        settings.RABBITMQ_PASSWORD
    )
    parameters = pika.ConnectionParameters(
        host=settings.RABBITMQ_HOST,
        port=settings.RABBITMQ_PORT,
        credentials=credentials,
        heartbeat=600,
        blocked_connection_timeout=300
    )
    return pika.BlockingConnection(parameters)


@app.post("/browse", response_model=BrowseResponse)
async def browse_listing(request: BrowseRequest):
    """
    Принимает URL объявления с Авито и отправляет задачу в очередь RabbitMQ.

    Args:
        request: Объект с URL для парсинга

    Returns:
        BrowseResponse: Статус операции

    Raises:
        HTTPException: При ошибках подключения к RabbitMQ
    """
    try:
        logger.info(f"Получен запрос на парсинг URL: {request.url}")

        # Подключение к RabbitMQ
        connection = get_rabbitmq_connection()
        channel = connection.channel()

        # Объявление очереди (если не существует)
        channel.queue_declare(
            queue=settings.RABBITMQ_QUEUE,
            durable=True  # Очередь переживет перезапуск RabbitMQ
        )

        # Формирование сообщения
        message = json.dumps({"url": str(request.url)})

        # Отправка сообщения в очередь
        channel.basic_publish(
            exchange='',
            routing_key=settings.RABBITMQ_QUEUE,
            body=message,
            properties=pika.BasicProperties(
                delivery_mode=2,  # Сообщение будет сохранено на диск
                content_type='application/json'
            )
        )

        logger.info(f"URL {request.url} успешно добавлен в очередь")

        connection.close()

        return BrowseResponse(
            status="success",
            message="URL добавлен в очередь на обработку",
            url=str(request.url)
        )

    except pika.exceptions.AMQPConnectionError as e:
        logger.error(f"Ошибка подключения к RabbitMQ: {e}")
        raise HTTPException(
            status_code=503,
            detail="Сервис очередей временно недоступен"
        )
    except Exception as e:
        logger.error(f"Неожиданная ошибка: {e}")
        raise HTTPException(
            status_code=500,
            detail=f"Внутренняя ошибка сервера: {str(e)}"
        )


@app.get("/health")
async def health_check():
    """
    Проверка здоровья сервиса.
    Используется для healthcheck в Docker.
    """
    try:
        # Проверяем подключение к RabbitMQ
        connection = get_rabbitmq_connection()
        connection.close()
        return {"status": "healthy", "rabbitmq": "connected"}
    except Exception as e:
        logger.error(f"Healthcheck failed: {e}")
        raise HTTPException(status_code=503, detail="Service unhealthy")


@app.get("/")
async def root():
    """Корневой эндпоинт"""
    return {
        "service": "Real Estate Browser Service",
        "version": "1.0.0",
        "endpoints": {
            "browse": "POST /browse",
            "health": "GET /health"
        }
    }
