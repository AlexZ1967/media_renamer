#!/usr/bin/env python3
"""
Простой и прямой тест Qwen2.5-VL модели
"""

import logging
import sys
from pathlib import Path
from PIL import Image
import traceback

# Настройка логирования
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def test_qwen():
    """Тестирует Qwen2.5-VL на одном изображении"""
    
    print("\n" + "="*70)
    print("🧪 ТЕСТ QWEN2.5-VL МОДЕЛИ")
    print("="*70 + "\n")
    
    try:
        # 1. Импорт
        print("1️⃣ Импорт QwenVLModel...")
        from open_models import QwenVLModel
        print("   ✓ QwenVLModel импортирована\n")
        
        # 2. Поиск изображения
        print("2️⃣ Поиск тестового изображения...")
        test_dir = Path("./test_media")
        images = list(test_dir.glob("*.jpg")) + list(test_dir.glob("*.png"))
        if not images:
            print("   ✗ Изображения не найдены!")
            return False
        test_image = images[0]
        print(f"   ✓ Найдено: {test_image.name}\n")
        
        # 3. Инициализация модели
        print("3️⃣ Инициализация Qwen2.5-VL (первый раз может занять 5-10 минут)...")
        print("   Загрузка модели с HuggingFace (~14GB)...")
        
        model = QwenVLModel(model_name="Qwen/Qwen2.5-VL-7B-Instruct", device="cuda")
        model.initialize()
        print("   ✓ Модель загружена\n")
        
        # 4. Загрузка изображения
        print("4️⃣ Загрузка изображения...")
        image = Image.open(test_image).convert('RGB')
        print(f"   ✓ Изображение загружено: {image.size}\n")
        
        # 5. Генерация описания
        print("5️⃣ Генерация описания...")
        description = model.describe_image(image)
        print(f"   ✓ Описание: {description}\n")
        
        # 6. Выгрузка модели
        print("6️⃣ Выгрузка модели...")
        model.unload()
        print("   ✓ Модель выгружена\n")
        
        print("="*70)
        print("✅ ТЕСТ УСПЕШЕН!")
        print("="*70)
        return True
        
    except Exception as e:
        print(f"\n❌ ОШИБКА: {type(e).__name__}")
        print(f"   {str(e)}")
        print("\nПолная ошибка:")
        traceback.print_exc()
        print("\n" + "="*70)
        print("❌ ТЕСТ НЕ ПРОЙДЕН")
        print("="*70)
        return False

if __name__ == "__main__":
    success = test_qwen()
    sys.exit(0 if success else 1)
