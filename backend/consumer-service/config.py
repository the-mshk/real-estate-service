"""
Конфигурация Consumer сервиса
"""
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Настройки приложения, загружаемые из переменных окружения"""

    # RabbitMQ настройки
    RABBITMQ_HOST: str = "rabbitmq"
    RABBITMQ_PORT: int = 5672
    RABBITMQ_USER: str = "guest"
    RABBITMQ_PASSWORD: str = "guest"
    RABBITMQ_QUEUE: str = "browse_queue"

    # Selenium Grid настройки
    SELENIUM_HUB_HOST: str = "selenium-hub"
    SELENIUM_HUB_PORT: int = 4444

    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
