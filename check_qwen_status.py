#!/usr/bin/env python3
"""
Проверка статуса загрузки Qwen2.5-VL модели
"""
import os
import sys
import subprocess
from pathlib import Path

def check_qwen_status():
    """Проверяет статус загрузки модели Qwen2.5-VL"""
    
    print("=" * 70)
    print("🔍 ПРОВЕРКА СТАТУСА ЗАГРУЗКИ QWEN2.5-VL")
    print("=" * 70)
    
    # 1. Проверка процесса загрузки
    print("\n1️⃣ Проверка процесса загрузки...")
    result = subprocess.run(
        "ps aux | grep '[l]oad_qwen_model' | grep -v grep",
        shell=True,
        capture_output=True,
        text=True
    )
    
    if result.stdout:
        print("   ✅ Процесс АКТИВЕН")
        # Показываем информацию о процессе
        lines = result.stdout.strip().split('\n')
        for line in lines:
            parts = line.split()
            if len(parts) >= 4:
                print(f"   - PID: {parts[1]}")
                print(f"   - CPU: {parts[2]}%")
                print(f"   - MEM: {parts[3]}%")
    else:
        print("   ❌ Процесс НЕ АКТИВЕН")
        print("   ℹ️  Загрузка уже завершилась или не была запущена")
    
    # 2. Проверка лога
    print("\n2️⃣ Проверка лога загрузки...")
    log_file = Path("qwen_load.log")
    if log_file.exists():
        with open(log_file, 'r', encoding='utf-8', errors='ignore') as f:
            lines = f.readlines()
        
        # Последние 5 строк
        last_lines = ''.join(lines[-5:])
        
        if "✅ МОДЕЛЬ УСПЕШНО ЗАГРУЖЕНА" in last_lines:
            print("   ✅ МОДЕЛЬ ЗАГРУЖЕНА УСПЕШНО!")
            return True
        elif "ERROR" in last_lines or "Traceback" in last_lines:
            print("   ❌ ОШИБКА в логе:")
            print("   " + "\n   ".join(lines[-10:]))
            return False
        else:
            print("   🔄 Загрузка в процессе")
            print("   Последние строки лога:")
            for line in lines[-3:]:
                line = line.strip()
                if line:
                    print(f"   - {line[:100]}")
    else:
        print("   ⚠️  Лог файл не найден (qwen_load.log)")
    
    # 3. Проверка кэша модели
    print("\n3️⃣ Проверка кэша модели Qwen2.5-VL...")
    cache_dir = Path.home() / ".cache" / "huggingface" / "hub" / "models--Qwen--Qwen2.5-VL-7B-Instruct"
    
    if cache_dir.exists():
        # Размер кэша
        result = subprocess.run(
            f"du -sh '{cache_dir}' 2>/dev/null | awk '{{print $1}}'",
            shell=True,
            capture_output=True,
            text=True
        )
        cache_size = result.stdout.strip()
        print(f"   ✅ Кэш найден: {cache_size}")
        
        # Количество файлов модели
        model_files = list(cache_dir.glob("snapshots/*/model*.safetensors"))
        if model_files:
            print(f"   ✅ Файлы модели найдены: {len(model_files)} файлов")
        
        # Проверка критических файлов
        config_file = list(cache_dir.glob("snapshots/*/config.json"))
        if config_file:
            print(f"   ✅ config.json найден")
        else:
            print(f"   ⚠️  config.json НЕ найден")
    else:
        print(f"   ❌ Кэш НЕ найден: {cache_dir}")
    
    # 4. Проверка размера (должен быть ~14GB)
    print("\n4️⃣ Проверка полноты загрузки...")
    if cache_dir.exists():
        result = subprocess.run(
            f"du -sb '{cache_dir}' 2>/dev/null | awk '{{print $1}}'",
            shell=True,
            capture_output=True,
            text=True
        )
        try:
            size_bytes = int(result.stdout.strip())
            size_gb = size_bytes / (1024**3)
            
            if size_gb >= 13:
                print(f"   ✅ Размер кэша: {size_gb:.1f}GB (полная загрузка)")
                return True
            elif size_gb >= 10:
                print(f"   🟡 Размер кэша: {size_gb:.1f}GB (почти готова)")
                return False
            else:
                print(f"   🔄 Размер кэша: {size_gb:.1f}GB (еще загружается)")
                return False
        except:
            pass
    
    # 5. Итоговое заключение
    print("\n" + "=" * 70)
    print("📊 ИТОГОВЫЙ СТАТУС")
    print("=" * 70)
    
    if log_file.exists():
        with open(log_file, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()
        
        if "✅ МОДЕЛЬ УСПЕШНО ЗАГРУЖЕНА" in content:
            print("✅ МОДЕЛЬ ПОЛНОСТЬЮ ЗАГРУЖЕНА И ГОТОВА К ИСПОЛЬЗОВАНИЮ!")
            print("\nВы можете использовать:")
            print("  python main.py --source ./test_media --model qwen2.5-vl --max-workers 2")
            return True
        elif "ERROR" not in content and "Traceback" not in content and result.stdout:
            print("🔄 МОДЕЛЬ ВСЕ ЕЩЕ ЗАГРУЖАЕТСЯ")
            print("\nПопроверьте позже:")
            print("  python check_qwen_status.py")
            return None
        else:
            print("❌ ОШИБКА ПРИ ЗАГРУЗКЕ")
            print("\nПроверьте лог:")
            print("  tail -50 qwen_load.log")
            return False
    
    return None

if __name__ == "__main__":
    status = check_qwen_status()
    
    if status is True:
        sys.exit(0)  # OK
    elif status is False:
        sys.exit(1)  # ERROR
    else:
        sys.exit(2)  # LOADING
