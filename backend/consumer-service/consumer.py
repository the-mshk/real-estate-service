"""
Consumer сервис для обработки задач из RabbitMQ.
Читает URL из очереди, парсит страницы с помощью Selenium и выводит HTML в лог.
"""
import pika
import json
import logging
import time
import sys
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, WebDriverException
from config import settings

# Настройка логирования
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger(__name__)


def get_selenium_driver():
    """
    Создает WebDriver для подключения к Selenium Grid.

    Returns:
        webdriver.Remote: Настроенный WebDriver
    """
    options = webdriver.ChromeOptions()
    options.add_argument('--headless')
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    options.add_argument('--disable-gpu')
    options.add_argument('--window-size=1920,1080')

    # Добавляем user-agent для обхода базовой защиты от ботов
    options.add_argument('user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36')

    driver = webdriver.Remote(
        command_executor=f'http://{settings.SELENIUM_HUB_HOST}:{settings.SELENIUM_HUB_PORT}/wd/hub',
        options=options
    )
    driver.set_page_load_timeout(30)

    return driver


def process_url(url: str):
    """
    Обрабатывает URL - открывает страницу через Selenium и выводит HTML в лог.

    Args:
        url: URL для обработки
    """
    driver = None
    try:
        logger.info(f"=" * 80)
        logger.info(f"Начало обработки URL: {url}")
        logger.info(f"=" * 80)

        # Создаем драйвер
        driver = get_selenium_driver()

        # Открываем страницу
        logger.info(f"Загрузка страницы: {url}")
        driver.get(url)

        # Ждем загрузки страницы
        time.sleep(3)

        # Получаем заголовок страницы
        page_title = driver.title
        logger.info(f"Заголовок страницы: {page_title}")

        # Получаем HTML страницы
        html = driver.page_source
        html_length = len(html)

        logger.info(f"Размер полученного HTML: {html_length} символов")
        logger.info(f"\n{'=' * 80}")
        logger.info(f"HTML СОДЕРЖИМОЕ СТРАНИЦЫ: {url}")
        logger.info(f"{'=' * 80}\n")

        # Выводим первые 10000 символов HTML (чтобы не переполнять лог)
        max_output = 10000
        if html_length > max_output:
            logger.info(html[:max_output])
            logger.info(f"\n... (обрезано {html_length - max_output} символов) ...")
        else:
            logger.info(html)

        logger.info(f"\n{'=' * 80}")
        logger.info(f"КОНЕЦ HTML СОДЕРЖИМОГО")
        logger.info(f"{'=' * 80}\n")

        logger.info(f"Успешно обработан URL: {url}")

    except TimeoutException:
        logger.error(f"Таймаут при загрузке страницы: {url}")
    except WebDriverException as e:
        logger.error(f"Ошибка WebDriver при обработке {url}: {e}")
    except Exception as e:
        logger.error(f"Неожиданная ошибка при обработке URL {url}: {e}", exc_info=True)
    finally:
        if driver:
            try:
                driver.quit()
                logger.info(f"WebDriver закрыт для URL: {url}")
            except Exception as e:
                logger.error(f"Ошибка при закрытии драйвера: {e}")


def callback(ch, method, properties, body):
    """
    Callback функция для обработки сообщений из RabbitMQ.

    Args:
        ch: Канал
        method: Метод
        properties: Свойства сообщения
        body: Тело сообщения
    """
    try:
        # Декодируем сообщение
        message = json.loads(body.decode('utf-8'))
        url = message.get('url')

        if not url:
            logger.error("Сообщение не содержит URL")
            ch.basic_nack(delivery_tag=method.delivery_tag, requeue=False)
            return

        logger.info(f"Получено сообщение из очереди: {url}")

        # Обрабатываем URL
        process_url(url)

        # Подтверждаем обработку сообщения
        ch.basic_ack(delivery_tag=method.delivery_tag)
        logger.info(f"Сообщение успешно обработано и подтверждено: {url}")

    except json.JSONDecodeError as e:
        logger.error(f"Ошибка декодирования JSON: {e}")
        ch.basic_nack(delivery_tag=method.delivery_tag, requeue=False)
    except Exception as e:
        logger.error(f"Ошибка в callback: {e}", exc_info=True)
        # В случае ошибки возвращаем сообщение в очередь
        ch.basic_nack(delivery_tag=method.delivery_tag, requeue=True)


def wait_for_rabbitmq():
    """Ожидает доступности RabbitMQ с повторными попытками"""
    max_retries = 30
    retry_delay = 2

    for attempt in range(max_retries):
        try:
            credentials = pika.PlainCredentials(
                settings.RABBITMQ_USER,
                settings.RABBITMQ_PASSWORD
            )
            connection = pika.BlockingConnection(
                pika.ConnectionParameters(
                    host=settings.RABBITMQ_HOST,
                    port=settings.RABBITMQ_PORT,
                    credentials=credentials,
                    heartbeat=600,
                    blocked_connection_timeout=300
                )
            )
            connection.close()
            logger.info("Успешное подключение к RabbitMQ")
            return True
        except Exception as e:
            logger.warning(f"Попытка {attempt + 1}/{max_retries} подключения к RabbitMQ не удалась: {e}")
            time.sleep(retry_delay)

    logger.error("Не удалось подключиться к RabbitMQ после всех попыток")
    return False


def main():
    """
    Главная функция consumer.
    Подключается к RabbitMQ и начинает обработку сообщений.
    """
    logger.info("Запуск Consumer сервиса")

    # Ждем доступности RabbitMQ
    if not wait_for_rabbitmq():
        sys.exit(1)

    try:
        # Подключаемся к RabbitMQ
        credentials = pika.PlainCredentials(
            settings.RABBITMQ_USER,
            settings.RABBITMQ_PASSWORD
        )

        connection = pika.BlockingConnection(
            pika.ConnectionParameters(
                host=settings.RABBITMQ_HOST,
                port=settings.RABBITMQ_PORT,
                credentials=credentials,
                heartbeat=600,
                blocked_connection_timeout=300
            )
        )

        channel = connection.channel()

        # Объявляем очередь (если не существует)
        channel.queue_declare(queue=settings.RABBITMQ_QUEUE, durable=True)

        # Устанавливаем prefetch_count = 1 для равномерного распределения нагрузки
        channel.basic_qos(prefetch_count=1)

        # Подписываемся на очередь
        channel.basic_consume(
            queue=settings.RABBITMQ_QUEUE,
            on_message_callback=callback,
            auto_ack=False  # Ручное подтверждение обработки
        )

        logger.info(f"Consumer запущен. Ожидание сообщений из очереди '{settings.RABBITMQ_QUEUE}'...")
        logger.info("Для остановки нажмите CTRL+C")

        # Начинаем слушать очередь
        channel.start_consuming()

    except KeyboardInterrupt:
        logger.info("Получен сигнал остановки. Завершение работы...")
        if 'channel' in locals():
            channel.stop_consuming()
        if 'connection' in locals():
            connection.close()
    except Exception as e:
        logger.error(f"Критическая ошибка: {e}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    main()
