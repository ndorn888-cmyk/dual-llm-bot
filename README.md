# Dual-LLM Telegram Bot (GigaChat + YandexGPT)

Telegram-бот с доступом к двум российским нейросетям: GigaChat (Sber) и YandexGPT (Yandex Cloud). Переключение модели командами.

## Функционал
- `/start` — приветствие и список команд
- `/model` — показать текущую модель
- `/model_gigachat` — переключить на GigaChat
- `/model_yandexgpt` — переключить на YandexGPT
- Любое текстовое сообщение → ответ выбранной LLM

## Стек
Python 3.10+, python-telegram-bot 20.x, gigachat (официальный SDK), requests, python-dotenv.

## Архитектура
- `bot.py` — хендлеры, команды, маршрутизация
- `gigachat_client.py` — официальный SDK GigaChat
- `yandexgpt_client.py` — raw API YandexGPT (requests)
- `config.py` — .env, настройка SSL-сертификата для российского CA

## Особенности
- **Два провайдера**: SDK vs raw API — разные подходы к интеграции
- **SSL**: GigaChat требует `russian_trusted_root_ca` — настроено через `REQUESTS_CA_BUNDLE`
- **Обработка ошибок**: логирование, возврат текста ошибки пользователю
- **Секреты**: `.env`, не в репозитории

## Запуск
1. `pip install -r requirements.txt`
2. Создать `.env`:
