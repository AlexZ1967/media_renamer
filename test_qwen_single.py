#!/usr/bin/env python3
"""
Быстрая проверка работы Qwen2.5-VL на одном изображении
"""

import logging
import sys
from pathlib import Path
from PIL import Image

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)

def test_qwen_model():
    """Тестирует Qwen2.5-VL модель"""
    
    try:
        logger.info("🔍 Импортирую QwenVLModel...")
        from open_models import QwenVLModel
        
        logger.info("✓ QwenVLModel успешно импортирована")
        
        # Найдем первое изображение в test_media
        test_media_path = Path("./test_media")
        image_files = list(test_media_path.glob("*.jpg")) + \
                      list(test_media_path.glob("*.png")) + \
                      list(test_media_path.glob("*.webp"))
        
        if not image_files:
            logger.error("❌ Изображения не найдены в test_media/")
            return False
        
        test_image = image_files[0]
        logger.info(f"📷 Тестовое изображение: {test_image.name}")
        
        # Загружаем модель
        logger.info("⏳ Инициализация Qwen2.5-VL модели (первый раз может занять время)...")
        logger.info("💾 Загрузка модели с Hugging Face (~14GB)...")
        
        model = QwenVLModel(
            model_name="Qwen/Qwen2.5-VL-7B-Instruct",
            device="cuda"
        )
        
        model.initialize()
        logger.info("✓ Модель успешно загружена")
        
        # Загружаем изображение
        logger.info(f"📂 Загрузка изображения: {test_image}")
        image = Image.open(test_image).convert('RGB')
        logger.info(f"✓ Изображение загружено: размер {image.size}")
        
        # Описываем изображение
        logger.info("🤖 Генерирую описание изображения...")
        description = model.describe_image(image)
        logger.info(f"✓ Описание получено: {description}")
        
        # Выгружаем модель
        logger.info("♻️ Выгружаю модель...")
        model.unload()
        logger.info("✓ Модель выгружена")
        
        return True
        
    except Exception as e:
        logger.error(f"❌ Ошибка: {type(e).__name__}: {e}", exc_info=True)
        return False

if __name__ == "__main__":
    logger.info("=" * 60)
    logger.info("ТЕСТ QWEN2.5-VL МОДЕЛИ")
    logger.info("=" * 60)
    
    success = test_qwen_model()
    
    logger.info("=" * 60)
    if success:
        logger.info("✅ ТЕСТ УСПЕШЕН - Qwen2.5-VL работает корректно!")
        sys.exit(0)
    else:
        logger.error("❌ ТЕСТ НЕ ПРОЙДЕН - есть ошибки")
        sys.exit(1)
