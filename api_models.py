"""
Работа с облачными API моделями для описания изображений (Google Gemini, Mistral)
"""

import logging
import base64
from typing import Optional
from pathlib import Path
from PIL import Image
import io
from config import MAX_DESCRIPTION_LENGTH, MAX_FILENAME_LENGTH

logger = logging.getLogger(__name__)


class GeminiAPIModel:
    """Обертка для работы с Google Gemini API"""
    
    def __init__(self, api_key: str):
        """
        Инициализирует модель Gemini
        
        Args:
            api_key: API ключ Google
        """
        self.api_key = api_key
        self.model_name = "gemini-2.0-flash"
        self.client = None
        self._initialized = False
        
        if not api_key:
            logger.warning("GOOGLE_API_KEY не установлен. Используйте переменную окружения.")
    
    def initialize(self):
        """Инициализирует клиент Gemini"""
        if self._initialized:
            return
        
        try:
            import google.generativeai as genai
            
            logger.info("Инициализация Google Gemini API")
            genai.configure(api_key=self.api_key)
            self.client = genai.GenerativeModel(self.model_name)
            self._initialized = True
            logger.info("✓ Google Gemini API успешно инициализирована")
            
        except ImportError:
            logger.error("Пакет google-generativeai не установлен")
            logger.error("Установите: pip install google-generativeai")
            raise
        except Exception as e:
            logger.error(f"Ошибка при инициализации Gemini API: {e}")
            raise
    
    def describe_image(self, image: Image.Image) -> str:
        """
        Описывает изображение с помощью Gemini
        
        Args:
            image: PIL Image объект
            
        Returns:
            Строка с описанием изображения
        """
        if not self._initialized:
            self.initialize()
        
        try:
            if self.client is None:
                logger.error("Клиент Gemini не инициализирован")
                return "unknown"
            
            if image is None:
                logger.error("Изображение равно None")
                return "unknown"
            
            # Конвертируем изображение в байты
            img_byte_arr = io.BytesIO()
            image.save(img_byte_arr, format='JPEG')
            img_byte_arr = img_byte_arr.getvalue()
            
            # Отправляем запрос к Gemini
            prompt = f"Опиши это изображение на английском одним предложением, не более {min(MAX_DESCRIPTION_LENGTH, MAX_FILENAME_LENGTH)} символов. Ответ должен быть конкретным и описывать основное содержимое."
            
            response = self.client.generate_content([
                prompt,
                {
                    "mime_type": "image/jpeg",
                    "data": base64.standard_b64encode(img_byte_arr).decode()
                }
            ])
            
            description = response.text.strip() if response.text else "unknown"
            
            # Очищаем описание
            description = self._clean_description(description)
            description = self._apply_length_limits(description)
            
            if not description or len(description) < 3:
                description = "image"
            
            return description
        
        except Exception as e:
            logger.error(f"Ошибка при описании изображения Gemini: {type(e).__name__}: {e}")
            return "unknown"
    
    def _clean_description(self, text: str) -> str:
        """Очищает описание от лишних символов"""
        # Удаляем кавычки, если есть
        text = text.strip('"\'')
        
        # Получаем первое предложение
        if '.' in text:
            text = text.split('.')[0].strip()
        
        # Удаляем лишние пробелы
        text = ' '.join(text.split())
        
        return text
    
    def _apply_length_limits(self, text: str) -> str:
        limit = min(MAX_DESCRIPTION_LENGTH, MAX_FILENAME_LENGTH)
        if len(text) <= limit:
            return text
        words = text.split()
        acc = []
        current_len = 0
        for word in words:
            add_len = len(word) + (1 if acc else 0)
            if current_len + add_len > limit:
                break
            acc.append(word)
            current_len += add_len
        if acc:
            return " ".join(acc)
        return text[:limit].rstrip()
    
    def _apply_length_limits(self, text: str) -> str:
        limit = min(MAX_DESCRIPTION_LENGTH, MAX_FILENAME_LENGTH)
        if len(text) > limit:
            text = text[:limit].rstrip()
        return text
    
    def unload(self):
        """Выгружает модель"""
        try:
            self.client = None
            self._initialized = False
            logger.info("✓ Gemini API выгружена из памяти")
        except Exception as e:
            logger.error(f"Ошибка при выгрузке Gemini API: {e}")


class MistralPixtralAPIModel:
    """Обертка для работы с Mistral Pixtral API"""
    
    def __init__(self, api_key: str):
        """
        Инициализирует модель Mistral Pixtral
        
        Args:
            api_key: API ключ Mistral
        """
        self.api_key = api_key
        self.model_name = "pixtral-12b-2409"
        self.client = None
        self._initialized = False
        
        if not api_key:
            logger.warning("MISTRAL_API_KEY не установлен. Используйте переменную окружения.")
    
    def initialize(self):
        """Инициализирует клиент Mistral"""
        if self._initialized:
            return
        
        try:
            from mistralai import Mistral
            
            logger.info("Инициализация Mistral Pixtral API")
            self.client = Mistral(api_key=self.api_key)
            self._initialized = True
            logger.info("✓ Mistral Pixtral API успешно инициализирована")
            
        except ImportError:
            logger.error("Пакет mistralai не установлен")
            logger.error("Установите: pip install mistralai")
            raise
        except Exception as e:
            logger.error(f"Ошибка при инициализации Mistral API: {e}")
            raise
    
    def describe_image(self, image: Image.Image) -> str:
        """
        Описывает изображение с помощью Mistral Pixtral
        
        Args:
            image: PIL Image объект
            
        Returns:
            Строка с описанием изображения
        """
        if not self._initialized:
            self.initialize()
        
        try:
            if self.client is None:
                logger.error("Клиент Mistral не инициализирован")
                return "unknown"
            
            if image is None:
                logger.error("Изображение равно None")
                return "unknown"
            
            # Конвертируем изображение в base64
            img_byte_arr = io.BytesIO()
            image.save(img_byte_arr, format='JPEG')
            img_byte_arr = img_byte_arr.getvalue()
            img_base64 = base64.standard_b64encode(img_byte_arr).decode()
            
            # Отправляем запрос к Mistral
            prompt = f"Describe this image in English with a short single sentence (no more than {min(MAX_DESCRIPTION_LENGTH, MAX_FILENAME_LENGTH)} characters). Focus on the main content."
            
            message = self.client.chat.complete(
                model=self.model_name,
                messages=[
                    {
                        "role": "user",
                        "content": [
                            {
                                "type": "text",
                                "text": prompt
                            },
                            {
                                "type": "image",
                                "image_url": f"data:image/jpeg;base64,{img_base64}"
                            }
                        ]
                    }
                ]
            )
            
            description = message.choices[0].message.content.strip() if message.choices else "unknown"
            
            # Очищаем описание
            description = self._clean_description(description)
            description = self._apply_length_limits(description)
            
            if not description or len(description) < 3:
                description = "image"
            
            return description
        
        except Exception as e:
            logger.error(f"Ошибка при описании изображения Mistral: {type(e).__name__}: {e}")
            return "unknown"
    
    def _clean_description(self, text: str) -> str:
        """Очищает описание от лишних символов"""
        # Удаляем кавычки, если есть
        text = text.strip('"\'')
        
        # Получаем первое предложение
        if '.' in text:
            text = text.split('.')[0].strip()
        
        # Удаляем лишние пробелы
        text = ' '.join(text.split())
        
        return text
    
    def unload(self):
        """Выгружает модель"""
        try:
            self.client = None
            self._initialized = False
            logger.info("✓ Mistral Pixtral API выгружена из памяти")
        except Exception as e:
            logger.error(f"Ошибка при выгрузке Mistral API: {e}")
