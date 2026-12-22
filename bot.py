import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

from config import TELEGRAM_BOT_TOKEN, DEFAULT_MODEL
from gigachat_client import gigachat_client
from yandexgpt_client import yandexgpt_client

# Настройка логирования
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Глобальная переменная для хранения выбранной модели (в памяти)
current_model = DEFAULT_MODEL

# ----- Обработчики команд Telegram -----
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обрабатывает команду /start"""
    welcome_text = (
        "🤖 Привет! Я интеллектуальный бот с доступом к двум мощным нейросетям:\n"
        "• GigaChat (от Sberbank)\n"
        "• YandexGPT (от Yandex Cloud)\n\n"
        "Доступные команды:\n"
        "/start - это приветственное сообщение\n"
        "/model - показать текущую активную модель\n"
        "/model_gigachat - переключиться на GigaChat\n"
        "/model_yandexgpt - переключиться на YandexGPT\n\n"
        "Просто напиши мне что-нибудь, и я отправлю твой вопрос выбранной нейросети!"
    )
    await update.message.reply_text(welcome_text)

async def show_model(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обрабатывает команду /model"""
    global current_model
    await update.message.reply_text(f"🧠 Текущая активная модель: **{current_model}**", parse_mode="Markdown")

async def set_model_gigachat(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обрабатывает команду /model_gigachat"""
    global current_model
    current_model = "gigachat"
    await update.message.reply_text("✅ Модель переключена на **GigaChat**.", parse_mode="Markdown")

async def set_model_yandexgpt(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обрабатывает команду /model_yandexgpt"""
    global current_model
    current_model = "yandexgpt"
    await update.message.reply_text("✅ Модель переключена на **YandexGPT**.", parse_mode="Markdown")

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обрабатывает все текстовые сообщения, не являющиеся командами."""
    global current_model
    user_text = update.message.text

    # Отправляем статус "печатает" и уведомление о начале обработки
    await update.message.reply_text(f"⏳ Отправляю ваш запрос в модель `{current_model}`...")

    try:
        if current_model == "gigachat":
            reply = gigachat_client.send_message(user_text)
        else:  # yandexgpt
            reply = yandexgpt_client.send_message(user_text)
        await update.message.reply_text(reply)
    except Exception as e:
        logger.error(f"Ошибка при обработке сообщения: {e}")
        await update.message.reply_text(f"❌ Произошла ошибка при обращении к нейросети:\n`{e}`", parse_mode="Markdown")

def main():
    """Основная функция для запуска бота."""
    # Проверяем, что токен бота загружен
    if not TELEGRAM_BOT_TOKEN:
        raise ValueError("❌ Токен Telegram бота не задан. Проверьте файл .env")

    # Создаем Application и регистрируем обработчики
    application = Application.builder().token(TELEGRAM_BOT_TOKEN).build()

    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("model", show_model))
    application.add_handler(CommandHandler("model_gigachat", set_model_gigachat))
    application.add_handler(CommandHandler("model_yandexgpt", set_model_yandexgpt))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    logger.info("🚀 Бот запускается...")
    application.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == "__main__":
    main()