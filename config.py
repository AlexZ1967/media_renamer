"""
Конфигурация приложения
"""

import os
from pathlib import Path

# Поддерживаемые расширения файлов
IMAGE_EXTENSIONS = {'.jpg', '.jpeg', '.png', '.gif', '.webp', '.bmp', '.tiff', '.ico'}
VIDEO_EXTENSIONS = {'.mp4', '.avi', '.mov', '.mkv', '.flv', '.wmv', '.webm', '.m4v', '.3gp'}
MEDIA_EXTENSIONS = IMAGE_EXTENSIONS | VIDEO_EXTENSIONS

# Параметры обработки
MAX_WORKERS = 2
VIDEO_FRAME_SAMPLE_RATE = 5  # Каждый N-й кадр видео
VIDEO_FRAME_INTERVAL_SECONDS = 2.0  # Интервал между кадрами для описания видео
VIDEO_MAX_FRAMES = 5  # Максимум кадров из видео для описания

# Доступные модели для описания изображений
AVAILABLE_MODELS = {
    "florence-base": {
        "id": "microsoft/Florence-2-base",
        "description": "Базовая модель Florence (быстрая, оптимальная для большинства)",
        "size": "~1.5GB",
        "performance": "быстрая",
        "type": "local",
        "requires_api": False
    },
    "florence-large": {
        "id": "microsoft/Florence-2-large",
        "description": "Большая модель Florence (точнее, но медленнее)",
        "size": "~5GB",
        "performance": "медленная",
        "type": "local",
        "requires_api": False
    },
    "llava-1.5": {
        "id": "llava-hf/llava-1.5-7b-hf",
        "description": "LLaVA 1.5 - отличная открытая модель (быстрая, ~7B параметров)",
        "size": "~15GB",
        "performance": "очень быстрая",
        "type": "local",
        "requires_api": False
    },
    "llava-next": {
        "id": "llava-hf/llava-v1.6-mistral-7b-hf",
        "description": "LLaVA Next - новая версия с Mistral (улучшенная, ~7B параметров)",
        "size": "~15GB",
        "performance": "очень быстрая",
        "type": "local",
        "requires_api": False
    },
    "qwen2.5-vl": {
        "id": "Qwen/Qwen2.5-VL-7B-Instruct",
        "description": "Qwen2.5-VL - новая версия от Alibaba (лучше точность, ~7B параметров)",
        "size": "~14GB",
        "performance": "быстрая",
        "type": "local",
        "requires_api": False
    },
    "internvl": {
        "id": "OpenGVLab/InternVL-Chat-V1-5",
        "description": "InternVL - отличная открытая модель (лучше качество, ~26B параметров)",
        "size": "~50GB",
        "performance": "медленная",
        "type": "local",
        "requires_api": False
    },
    "mobilevlm": {
        "id": "MTLab/MobileVLM-3B",
        "description": "MobileVLM - легкая и быстрая модель (только ~3B параметров)",
        "size": "~7GB",
        "performance": "очень быстрая",
        "type": "local",
        "requires_api": False
    },
    "blip2": {
        "id": "Salesforce/blip2-opt-6.7b",
        "description": "BLIP-2 модель (альтернативная, хорошая точность)",
        "size": "~12GB",
        "performance": "медленная",
        "type": "local",
        "requires_api": False
    },
    "gemini": {
        "id": "gemini-2.0-flash",
        "description": "Google Gemini API (облачная, самая быстрая, требует API ключ)",
        "size": "облачная",
        "performance": "очень быстрая",
        "type": "api",
        "requires_api": True,
        "provider": "google"
    },
    "mistral-pixtral": {
        "id": "pixtral-12b-2409",
        "description": "Mistral Pixtral API (облачная, отличная точность, требует API ключ)",
        "size": "облачная",
        "performance": "быстрая",
        "type": "api",
        "requires_api": True,
        "provider": "mistral"
    }
}

# Параметры модели Florence (по умолчанию)
FLORENCE_MODEL_ID = AVAILABLE_MODELS["florence-base"]["id"]
DEVICE = "cuda" if os.environ.get('DEVICE') != 'cpu' else "cpu"

# API ключи (из переменных окружения)
GOOGLE_API_KEY = os.environ.get('GOOGLE_API_KEY', '')
MISTRAL_API_KEY = os.environ.get('MISTRAL_API_KEY', '')

# Длина описания и итогового имени файла
MAX_DESCRIPTION_LENGTH = 100  # Максимальная длина описания (обрезаем ответы модели)
MIN_DESCRIPTION_LENGTH = 10   # Минимальная длина описания
MAX_FILENAME_LENGTH = 80      # Максимальная длина итогового имени файла (после санитизации)
MAX_FILENAME_BUFFER = 15      # Дополнительный запас символов перед жёстким усечением

# Язык названия файлов: en (английский), ru (русский), ru-translit (русский, транслитерация)
NAME_LANGUAGE = os.environ.get("NAME_LANGUAGE", "en")

# Управляющие фразы для моделей (по языку и типу)
MODEL_PROMPTS = {
    "en": {
        "default": "Describe this image in English with one short sentence.",
        "florence": "Describe the image in English with one short sentence.",
        "qwen": "Describe this image in English with a concise sentence.",
    },
    "ru": {
        "default": "Опиши это изображение на русском одним коротким предложением.",
        "florence": "Опиши изображение на русском одним предложением.",
        "qwen": "Опиши это изображение на русском кратким предложением.",
    },
    "ru-translit": {
        "default": "Опиши это изображение по-русски, но верни ответ латиницей (транслитерация).",
        "florence": "Опиши изображение по-русски, но верни текст латиницей (транслитерация).",
        "qwen": "Опиши это изображение по-русски, но верни текст латиницей (транслитерация), не более {max_chars} символов.",
    },
}

# Путь для кэша моделей
CACHE_DIR = Path.home() / ".cache" / "huggingface"

# Логирование
LOG_DIR = Path.cwd()
LOG_FILE = LOG_DIR / "rename_log.json"
