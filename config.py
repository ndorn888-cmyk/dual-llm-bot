import os
from pathlib import Path
from dotenv import load_dotenv

# Загружаем переменные из файла .env
load_dotenv()

BASE_DIR = Path(__file__).parent
CERT_PATH = BASE_DIR / "certificates" / "russian_trusted_root_ca_pem.crt"

# --- Настройки GigaChat ---
GIGACHAT_CREDENTIALS = os.getenv("GIGACHAT_AUTH_KEY")

# КРИТИЧЕСКИ ВАЖНО: Указываем системе путь к корневому сертификату для SSL-верификации
if CERT_PATH.exists():
    os.environ['REQUESTS_CA_BUNDLE'] = str(CERT_PATH)
    os.environ['SSL_CERT_FILE'] = str(CERT_PATH)

# --- Настройки YandexGPT ---
YANDEX_CLOUD_FOLDER_ID = os.getenv("YANDEX_CLOUD_FOLDER_ID")
YANDEX_CLOUD_API_KEY = os.getenv("YANDEX_CLOUD_API_KEY")
YANDEXGPT_API_URL = "https://llm.api.cloud.yandex.net/foundationModels/v1/completion"

# --- Настройки Telegram ---
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

# Модель по умолчанию
DEFAULT_MODEL = "gigachat"