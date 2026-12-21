# Price Parser (Вариант 3)

Модульный парсер цен: HTTP-загрузка, разбор DOM, нормализация, SQLite-история, CSV-экспорт, уведомления, планировщик.

## Установка
pip install -r requirements.txt

## Запуск
python main.py

## Тесты
pytest

## Переменные окружения
- TELEGRAM_BOT_TOKEN
- TELEGRAM_CHAT_ID
- PRICE_DB_PATH (по умолчанию prices.db)
- CHECK_INTERVAL_MINUTES (по умолчанию 30)
