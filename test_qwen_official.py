#!/usr/bin/env python3
"""
Альтернативный тест Qwen2.5-VL с использованием официального кода Qwen
"""

import torch
from PIL import Image
from pathlib import Path

print("\n🧪 АЛЬТЕРНАТИВНЫЙ ТЕСТ QWEN2.5-VL (официальный метод)\n")

try:
    print("1️⃣ Импорт зависимостей...")
    from transformers import Qwen2VLProcessor, AutoModel
    print("   ✓ Импорт успешен\n")
    
    # Из официальной документации Qwen
    model_id = "Qwen/Qwen2.5-VL-7B-Instruct"
    
    print(f"2️⃣ Загрузка процессора для {model_id}...")
    processor = Qwen2VLProcessor.from_pretrained(model_id)
    print("   ✓ Процессор загружен\n")
    
    print("3️⃣ Загрузка модели (это займет 5-10 минут)...")
    model = AutoModel.from_pretrained(
        model_id,
        torch_dtype=torch.float16,
        attn_implementation="flash_attention_2",
        device_map="auto",
    )
    print("   ✓ Модель загружена\n")
    
    # Загрузим тестовое изображение
    test_dir = Path("./test_media")
    images = list(test_dir.glob("*.jpg"))
    if not images:
        print("   ✗ Изображения не найдены")
    else:
        image_path = images[0]
        print(f"4️⃣ Загрузка изображения: {image_path.name}")
        image = Image.open(image_path)
        print(f"   ✓ Изображение размер: {image.size}\n")
        
        print("5️⃣ Генерация описания...")
        # Подготовляем входные данные
        text = "Describe this image in English."
        
        inputs = processor(text=text, images=[image], return_tensors='pt')
        
        print("   ✓ Входные данные подготовлены\n")
        print("6️⃣ Инфер модели...")
        
        with torch.no_grad():
            output_ids = model.generate(**inputs.to(model.device), max_new_tokens=256)
        
        print("   ✓ Генерация завершена\n")
        
        print("7️⃣ Декодирование результата...")
        result = processor.batch_decode(output_ids, skip_special_tokens=True)
        description = result[0]
        print(f"   ✓ Описание: {description}\n")
        
        print("="*70)
        print("✅ АЛЬТЕРНАТИВНЫЙ ТЕСТ УСПЕШЕН!")
        print("="*70)
        
except Exception as e:
    print(f"\n❌ ОШИБКА: {type(e).__name__}")
    print(f"   {str(e)}")
    import traceback
    traceback.print_exc()
    print("\n" + "="*70)
    print("❌ АЛЬТЕРНАТИВНЫЙ ТЕСТ НЕ ПРОЙДЕН")
    print("="*70)
