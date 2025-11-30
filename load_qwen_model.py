#!/usr/bin/env python3
"""
Загрузка Qwen2.5-VL с контролем процесса и обработкой ошибок
"""
import os
os.environ['HF_HUB_ENABLE_HF_TRANSFER'] = '0'  # Отключим параллельную загрузку
os.environ['TRANSFORMERS_CACHE'] = os.path.expanduser('~/.cache/huggingface/hub')

import sys
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def main():
    try:
        logger.info("=" * 60)
        logger.info("ЗАГРУЗКА QWEN2.5-VL МОДЕЛИ")
        logger.info("=" * 60)
        
        logger.info("\n1️⃣ Импорт зависимостей...")
        from transformers import AutoProcessor, Qwen2VLForConditionalGeneration
        import torch
        
        logger.info("   ✓ Зависимости загружены")
        
        model_id = "Qwen/Qwen2.5-VL-7B-Instruct"
        
        logger.info(f"\n2️⃣ Загрузка процессора: {model_id}")
        processor = AutoProcessor.from_pretrained(model_id)
        logger.info("   ✓ Процессор загружен")
        
        logger.info(f"\n3️⃣ Загрузка модели (это может занять 10-20 минут)...")
        logger.info("   📝 Загружаются файлы по одному (без параллелизма для стабильности)...")
        
        model = Qwen2VLForConditionalGeneration.from_pretrained(
            model_id,
            torch_dtype="auto",
            device_map="auto",
            trust_remote_code=True,
            low_cpu_mem_usage=True
        )
        logger.info("   ✓ Модель загружена успешно!")
        
        logger.info(f"\n4️⃣ Проверка модели...")
        logger.info(f"   - Тип модели: {type(model).__name__}")
        logger.info(f"   - Уровень квантования: {model.dtype}")
        if hasattr(model, 'device'):
            logger.info(f"   - Устройство: {model.device}")
        
        logger.info(f"\n5️⃣ Проверка GPU памяти...")
        if torch.cuda.is_available():
            logger.info(f"   - CUDA доступна: Да")
            logger.info(f"   - GPU: {torch.cuda.get_device_name(0)}")
            logger.info(f"   - Используется: {torch.cuda.memory_allocated() / 1e9:.2f}GB")
            logger.info(f"   - Доступно: {torch.cuda.get_device_properties(0).total_memory / 1e9:.2f}GB")
        else:
            logger.info(f"   - CUDA доступна: Нет")
        
        logger.info("\n" + "=" * 60)
        logger.info("✅ МОДЕЛЬ УСПЕШНО ЗАГРУЖЕНА И ГОТОВА К ИСПОЛЬЗОВАНИЮ!")
        logger.info("=" * 60)
        return 0
        
    except Exception as e:
        logger.error(f"\n❌ ОШИБКА: {type(e).__name__}: {e}", exc_info=True)
        return 1

if __name__ == "__main__":
    sys.exit(main())
