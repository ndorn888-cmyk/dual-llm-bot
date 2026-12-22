import requests
import logging
from config import YANDEX_CLOUD_API_KEY, YANDEX_CLOUD_FOLDER_ID, YANDEXGPT_API_URL

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class YandexGPTClient:
    def __init__(self):
        self.api_key = YANDEX_CLOUD_API_KEY
        self.folder_id = YANDEX_CLOUD_FOLDER_ID

    def send_message(self, text: str) -> str:
        """Отправляет сообщение в YandexGPT (Yandex Foundational Models API) и возвращает ответ."""
        headers = {
            "Authorization": f"Api-Key {self.api_key}",
            "Content-Type": "application/json"
        }
        payload = {
            "modelUri": f"gpt://{self.folder_id}/yandexgpt-lite",
            "messages": [{"role": "user", "text": text}],
            "completionOptions": {
                "stream": False,
                "temperature": 0.7,
                "maxTokens": 2000
            }
        }
        try:
            response = requests.post(YANDEXGPT_API_URL, headers=headers, json=payload, timeout=30)
            response.raise_for_status()  # Генерирует исключение при кодах 4xx/5xx
            return response.json()["result"]["alternatives"][0]["message"]["text"]
        except Exception as e:
            logger.error(f"❌ Ошибка запроса к YandexGPT API: {e}")
            return f"⚠️ Ошибка YandexGPT API: {e}"

# Создаем глобальный экземпляр для удобного импорта
yandexgpt_client = YandexGPTClient()