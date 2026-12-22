import logging
from gigachat import GigaChat
from config import GIGACHAT_CREDENTIALS

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class GigaChatClient:
    def __init__(self):
        """Инициализация клиента с использованием ОФИЦИАЛЬНОГО SDK GigaChat."""
        try:
            # SDK автоматически управляет получением и обновлением токена
            self._client = GigaChat(credentials=GIGACHAT_CREDENTIALS, verify_ssl_certs=False)
            logger.info("✅ Клиент GigaChat (официальный SDK) успешно инициализирован.")
        except Exception as e:
            logger.error(f"❌ Ошибка при инициализации GigaChat: {e}")
            raise

    def send_message(self, text: str) -> str:
        """Отправляет сообщение в GigaChat и возвращает ответ."""
        try:
            response = self._client.chat(text)
            return response.choices[0].message.content
        except Exception as e:
            logger.error(f"❌ Ошибка при запросе к GigaChat: {e}")
            return f"⚠️ Ошибка GigaChat API: {e}"

# Создаем глобальный экземпляр для удобного импорта
gigachat_client = GigaChatClient()