#!/usr/bin/env python3
"""
Тест Qwen2.5-VL с использованием улучшенного процесса описания.
Проверяет, что модель может загружаться и описывать изображения.
"""
import sys
import torch
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

# ============================================================================
# СОЗДАНИЕ ТЕСТОВОГО ИЗОБРАЖЕНИЯ
# ============================================================================

def create_test_image(filename: str = "test_qwen_image.jpg"):
    """Создаёт простое тестовое изображение для проверки Qwen"""
    img = Image.new('RGB', (640, 480), color=(73, 109, 137))  # grey-blue background
    draw = ImageDraw.Draw(img)
    
    # Нарисуем несколько фигур
    # Красный квадрат
    draw.rectangle([50, 50, 250, 250], fill=(255, 0, 0), outline=(255, 255, 0), width=3)
    
    # Зелёный круг
    draw.ellipse([350, 100, 550, 300], fill=(0, 255, 0), outline=(0, 0, 255), width=3)
    
    # Синий треугольник
    draw.polygon([(320, 350), (150, 470), (490, 470)], fill=(0, 0, 255), outline=(255, 255, 0), width=2)
    
    # Текст
    draw.text((150, 10), "Test Image for Qwen2.5-VL", fill=(255, 255, 255))
    
    img.save(filename)
    print(f"✓ Создано тестовое изображение: {filename}")
    return filename

# ============================================================================
# ТЕСТ ЗАГРУЗКИ И ОПИСАНИЯ
# ============================================================================

def test_qwen_describe():
    """Тестирует загрузку Qwen и описание изображения"""
    
    print("=" * 80)
    print("ТЕСТ QWEN2.5-VL DESCRIBE_IMAGE")
    print("=" * 80)
    print()
    
    # Проверим наличие зависимостей
    print("[1/5] Проверка зависимостей...")
    try:
        from transformers import AutoProcessor, AutoModel
        print("  ✓ transformers OK")
    except ImportError as e:
        print(f"  ✗ transformers: {e}")
        return False
    
    print()
    
    # Создадим тестовое изображение
    print("[2/5] Создание тестового изображения...")
    test_img_path = create_test_image()
    
    print()
    
    # Загружаем модель
    print("[3/5] Загрузка модели Qwen2.5-VL...")
    MODEL_ID = "Qwen/Qwen2.5-VL-7B-Instruct"
    
    try:
        from transformers import Qwen2_5_VLForConditionalGeneration
        
        use_fp16 = torch.cuda.is_available()
        torch_dtype = torch.float16 if use_fp16 else None
        
        print(f"  Model: {MODEL_ID}")
        print(f"  Device: {'CUDA' if torch.cuda.is_available() else 'CPU'}")
        print(f"  Dtype: {torch_dtype}")
        print()
        
        processor = AutoProcessor.from_pretrained(MODEL_ID, trust_remote_code=True)
        print("  ✓ Процессор загружен")
        
        model = Qwen2_5_VLForConditionalGeneration.from_pretrained(
            MODEL_ID,
            torch_dtype=torch_dtype,
            device_map="auto",
            trust_remote_code=True,
            low_cpu_mem_usage=True,
        )
        print("  ✓ Модель загружена")
        
    except Exception as e:
        print(f"  ✗ Ошибка при загрузке: {e}")
        return False
    
    print()
    
    # Открываем изображение
    print("[4/5] Загрузка изображения...")
    image = Image.open(test_img_path).convert("RGB")
    print(f"  ✓ Изображение загружено: {image.size}")
    
    print()
    
    # Описываем изображение (используя улучшенный метод)
    print("[5/5] Описание изображения с помощью Qwen2.5-VL...")
    
    try:
        # Формируем сообщение в формате Qwen-VL (как в вашем примере)
        messages = [
            {
                "role": "user",
                "content": [
                    {"type": "image", "image": image},
                    {
                        "type": "text",
                        "text": "Опиши содержимое этого изображения одним коротким предложением на русском языке (не больше 12 слов). Без лишних пояснений, только само описание."
                    },
                ],
            }
        ]
        
        # Применяем chat template
        text = processor.apply_chat_template(
            messages,
            tokenize=False,
            add_generation_prompt=True,
        )
        
        # Обработка изображения и видео
        try:
            from qwen_vl_utils import process_vision_info
            vision_info = process_vision_info(messages)
            # process_vision_info возвращает (image_inputs, video_inputs, [video_metadata])
            if isinstance(vision_info, tuple) and len(vision_info) == 3:
                image_inputs, video_inputs, _ = vision_info
            else:
                image_inputs, video_inputs = vision_info[:2]
            print("  ✓ Используется qwen_vl_utils для обработки изображений")
        except ImportError:
            # Fallback: используем только изображения
            image_inputs = [image]
            video_inputs = None  # Важно: None вместо [] для пустого списка
            print("  ℹ️  qwen_vl_utils не установлена, используем простой способ")
        
        # Подготовка входных данных
        inputs = processor(
            text=[text],
            images=image_inputs,
            videos=video_inputs,
            padding=True,
            return_tensors="pt",
        ).to(model.device)
        
        print(f"  ✓ Входные данные подготовлены (device: {model.device})")
        
        # Генерируем описание
        with torch.no_grad():
            generated_ids = model.generate(
                **inputs,
                max_new_tokens=64,
            )
        
        # Обрезаем префикс prompt'а
        generated_ids_trimmed = [
            out_ids[len(in_ids):]
            for in_ids, out_ids in zip(inputs.input_ids, generated_ids)
        ]
        
        description = processor.batch_decode(
            generated_ids_trimmed,
            skip_special_tokens=True,
            clean_up_tokenization_spaces=True,
        )[0]
        
        description = description.strip()
        
        print()
        print("=" * 80)
        print("✅ УСПЕХ! Модель успешно описала изображение:")
        print("=" * 80)
        print(f"📝 Описание: {description}")
        print("=" * 80)
        print()
        
        # Очистка
        del model
        del processor
        torch.cuda.empty_cache()
        
        return True
        
    except Exception as e:
        print(f"  ✗ Ошибка при описании: {type(e).__name__}: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = test_qwen_describe()
    sys.exit(0 if success else 1)
