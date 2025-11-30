#!/usr/bin/env python3
"""
Диагностика загрузки Qwen2.5-VL: проверка кэша HF, попытка инициализации,
и рекомендации по исправлению.
"""
import os
import sys
import glob
import torch
from pathlib import Path

# ============================================================================
# 1. ПРОВЕРКА КЭША И ШАРД-ФАЙЛОВ
# ============================================================================

def check_cache_shards(model_id="Qwen/Qwen2.5-VL-7B-Instruct", cache_dir="~/.cache/huggingface/hub"):
    """Проверяет наличие шард-файлов модели в HF кэше."""
    cache_dir = os.path.expanduser(cache_dir)
    hf_model_dir_name = f"models--{model_id.replace('/', '--')}"
    
    model_cache_dir = None
    for root, dirs, files in os.walk(cache_dir):
        if hf_model_dir_name in root:
            model_cache_dir = root
            break
    
    if not model_cache_dir:
        return {"status": "not_found", "cache_dir": None, "shards": []}
    
    # Найти все shards
    shards = glob.glob(os.path.join(model_cache_dir, "**", "*safetensors"), recursive=True)
    shards += glob.glob(os.path.join(model_cache_dir, "**", "pytorch_model*.bin"), recursive=True)
    shards = sorted(set(shards))
    
    # Получить размер кэша
    total_size = 0
    for shard in shards:
        total_size += os.path.getsize(shard)
    total_size_gb = total_size / (1024**3)
    
    return {
        "status": "found",
        "cache_dir": model_cache_dir,
        "shard_count": len(shards),
        "shard_files": [os.path.basename(s) for s in shards],
        "total_size_gb": round(total_size_gb, 2),
        "shards": shards
    }

# ============================================================================
# 2. ПОПЫТКА ЗАГРУЗКИ МОДЕЛИ С РАЗНЫМИ СТРАТЕГИЯМИ
# ============================================================================

def try_load_qwen():
    """Пробует загрузить модель с разными стратегиями."""
    results = []
    MODEL_ID = "Qwen/Qwen2.5-VL-7B-Instruct"
    
    # Стратегия 1: AutoModel + AutoProcessor (наиболее совместима)
    results.append({
        "strategy": "AutoModel + AutoProcessor (safest)",
        "status": None,
        "error": None,
        "model_type": None,
        "device": None
    })
    
    try:
        from transformers import AutoModel, AutoProcessor
        print("[1/3] Попытка 1: AutoModel + AutoProcessor...")
        
        processor = AutoProcessor.from_pretrained(MODEL_ID, trust_remote_code=True)
        model = AutoModel.from_pretrained(
            MODEL_ID,
            torch_dtype=torch.float16 if torch.cuda.is_available() else None,
            device_map="auto" if torch.cuda.is_available() else None,
            low_cpu_mem_usage=True,
            trust_remote_code=True,
        )
        
        results[-1]["status"] = "success"
        results[-1]["model_type"] = type(model).__name__
        results[-1]["device"] = str(getattr(model, "device", "unknown"))
        hf_map = getattr(model, "hf_device_map", None)
        if hf_map:
            results[-1]["hf_device_map"] = str(hf_map)[:100]  # first 100 chars
        print(f"   ✓ Успешно! Тип модели: {type(model).__name__}, Device: {results[-1]['device']}")
        return model, processor, results
    except Exception as e:
        results[-1]["status"] = "failed"
        results[-1]["error"] = str(e)[:200]
        print(f"   ✗ Ошибка: {str(e)[:100]}")
    
    # Стратегия 2: Qwen2_5_VLForConditionalGeneration (специализированный класс)
    results.append({
        "strategy": "Qwen2_5_VLForConditionalGeneration (specific class)",
        "status": None,
        "error": None,
        "model_type": None,
        "device": None
    })
    
    try:
        from transformers import Qwen2_5_VLForConditionalGeneration, AutoProcessor
        print("[2/3] Попытка 2: Qwen2_5_VLForConditionalGeneration...")
        
        processor = AutoProcessor.from_pretrained(MODEL_ID, trust_remote_code=True)
        model = Qwen2_5_VLForConditionalGeneration.from_pretrained(
            MODEL_ID,
            torch_dtype=torch.float16 if torch.cuda.is_available() else None,
            device_map="auto" if torch.cuda.is_available() else None,
            low_cpu_mem_usage=True,
            trust_remote_code=True,
        )
        
        results[-1]["status"] = "success"
        results[-1]["model_type"] = type(model).__name__
        results[-1]["device"] = str(getattr(model, "device", "unknown"))
        hf_map = getattr(model, "hf_device_map", None)
        if hf_map:
            results[-1]["hf_device_map"] = str(hf_map)[:100]
        print(f"   ✓ Успешно! Тип модели: {type(model).__name__}, Device: {results[-1]['device']}")
        return model, processor, results
    except Exception as e:
        results[-1]["status"] = "failed"
        results[-1]["error"] = str(e)[:200]
        print(f"   ✗ Ошибка: {str(e)[:100]}")
    
    # Стратегия 3: Qwen2VLForConditionalGeneration (старый класс, для совместимости)
    results.append({
        "strategy": "Qwen2VLForConditionalGeneration (legacy class)",
        "status": None,
        "error": None,
        "model_type": None,
        "device": None
    })
    
    try:
        from transformers import Qwen2VLForConditionalGeneration, AutoProcessor
        print("[3/3] Попытка 3: Qwen2VLForConditionalGeneration (legacy)...")
        
        processor = AutoProcessor.from_pretrained(MODEL_ID, trust_remote_code=True)
        model = Qwen2VLForConditionalGeneration.from_pretrained(
            MODEL_ID,
            torch_dtype=torch.float16 if torch.cuda.is_available() else None,
            device_map="auto" if torch.cuda.is_available() else None,
            low_cpu_mem_usage=True,
            trust_remote_code=True,
        )
        
        results[-1]["status"] = "success"
        results[-1]["model_type"] = type(model).__name__
        results[-1]["device"] = str(getattr(model, "device", "unknown"))
        hf_map = getattr(model, "hf_device_map", None)
        if hf_map:
            results[-1]["hf_device_map"] = str(hf_map)[:100]
        print(f"   ✓ Успешно! Тип модели: {type(model).__name__}, Device: {results[-1]['device']}")
        return model, processor, results
    except Exception as e:
        results[-1]["status"] = "failed"
        results[-1]["error"] = str(e)[:200]
        print(f"   ✗ Ошибка: {str(e)[:100]}")
    
    return None, None, results

# ============================================================================
# 3. ВЫВОД ДИАГНОСТИКИ
# ============================================================================

def main():
    print("=" * 80)
    print("ДИАГНОСТИКА ЗАГРУЗКИ QWEN2.5-VL")
    print("=" * 80)
    print()
    
    # Проверка окружения
    print("📊 ОКРУЖЕНИЕ:")
    print(f"  Python: {sys.version.split()[0]}")
    print(f"  PyTorch: {torch.__version__}")
    print(f"  CUDA доступен: {torch.cuda.is_available()}")
    if torch.cuda.is_available():
        print(f"  CUDA device: {torch.cuda.get_device_name(0)}")
        print(f"  CUDA memory: {torch.cuda.get_device_properties(0).total_memory / 1024**3:.1f} GB")
    print()
    
    # Проверка кэша
    print("📁 КЭША HUGGINGFACE:")
    cache_info = check_cache_shards()
    if cache_info["status"] == "found":
        print(f"  ✓ Модель найдена в кэше")
        print(f"  📍 Директория: {cache_info['cache_dir']}")
        print(f"  📦 Шард-файлов: {cache_info['shard_count']}/5")
        print(f"  💾 Общий размер: {cache_info['total_size_gb']} GB")
        print(f"  Файлы:")
        for shard in cache_info['shard_files']:
            print(f"    - {shard}")
    else:
        print(f"  ✗ Модель НЕ найдена в кэше")
    print()
    
    # Попытка загрузки
    print("🔄 ПОПЫТКИ ЗАГРУЗКИ:")
    model, processor, load_results = try_load_qwen()
    
    print()
    print("📋 РЕЗУЛЬТАТЫ ПОПЫТОК:")
    for i, result in enumerate(load_results, 1):
        print(f"\n  [{i}] {result['strategy']}")
        if result["status"] == "success":
            print(f"      ✅ УСПЕШНО")
            print(f"      Тип модели: {result['model_type']}")
            print(f"      Device: {result['device']}")
            if "hf_device_map" in result:
                print(f"      Device map: {result['hf_device_map']}")
        else:
            print(f"      ❌ НЕУДАЧА")
            print(f"      Ошибка: {result['error']}")
    
    print()
    print("=" * 80)
    print("📝 ВЫВОДЫ И РЕКОМЕНДАЦИИ:")
    print("=" * 80)
    
    if model is not None:
        print("✅ МОДЕЛЬ УСПЕШНО ЗАГРУЖЕНА И ГОТОВА К ИСПОЛЬЗОВАНИЮ!")
        print(f"   Используйте стратегию загрузки выше в вашем коде.")
    else:
        print("❌ ВСЕ ПОПЫТКИ ЗАГРУЗКИ НЕУДАЧНЫ")
        print()
        print("ВОЗМОЖНЫЕ ПРИЧИНЫ И РЕШЕНИЯ:")
        print("1. Несоответствие версии transformers:")
        print("   → Обновите: pip install --upgrade transformers")
        print()
        print("2. Отсутствие accelerate для device_map:")
        print("   → Установите: pip install accelerate")
        print()
        print("3. Несоответствие типов модели (qwen2_5_vl vs qwen2_vl):")
        print("   → Попробуйте usar AutoModel вместо специализированного класса")
        print("   → Или удалите кэш и заново загрузите: rm -rf ~/.cache/huggingface/hub/models--Qwen--Qwen2.5-VL-7B-Instruct")
        print()
        print("4. Недостаточно GPU памяти:")
        print("   → Используйте torch.float16 для экономии памяти")
        print("   → Или загрузите на CPU: device_map=None")
        print()
        print("5. Проверьте лог сохранённый ранее:")
        print("   → tail -n 100 qwen_load.log")
    
    print()
    print("=" * 80)

if __name__ == "__main__":
    main()
