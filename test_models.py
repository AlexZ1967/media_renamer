#!/usr/bin/env python3
"""
Тест использования программы с разными моделями
"""

import subprocess
import sys
from pathlib import Path

def run_test(model_name, max_workers=1, dry_run=True):
    """Запускает программу с указанной моделью"""
    
    cmd = [
        sys.executable,
        "main.py",
        "--source", "./test_media",
        "--model", model_name,
        "--max-workers", str(max_workers),
    ]
    
    if dry_run:
        cmd.append("--dry-run")
    
    print(f"\n{'='*60}")
    print(f"🧪 Тест: {model_name}")
    print(f"{'='*60}")
    print(f"Команда: {' '.join(cmd)}")
    print(f"{'='*60}")
    
    try:
        result = subprocess.run(cmd, capture_output=False, timeout=120)
        return result.returncode == 0
    except subprocess.TimeoutExpired:
        print(f"❌ Timeout при тестировании {model_name}")
        return False
    except Exception as e:
        print(f"❌ Ошибка: {e}")
        return False

if __name__ == "__main__":
    # Тестируем Florence (быстрая и стабильная)
    print("🚀 ТЕСТИРОВАНИЕ ПРОГРАММЫ С РАЗНЫМИ МОДЕЛЯМИ")
    
    # Сначала протестируем Florence
    results = {}
    
    # Florence-base
    print("\n1️⃣ Тестируем Florence-base (быстрая, уже работает)...")
    results['florence-base'] = run_test('florence-base', dry_run=True)
    
    if results['florence-base']:
        print("✅ Florence-base работает!")
    
    # LLaVA
    print("\n2️⃣ Тестируем LLaVA-1.5...")
    results['llava-1.5'] = run_test('llava-1.5', dry_run=True)
    
    # Итоги
    print(f"\n{'='*60}")
    print("📊 ИТОГИ ТЕСТИРОВАНИЯ")
    print(f"{'='*60}")
    for model, success in results.items():
        status = "✅ УСПЕХ" if success else "❌ ОШИБКА"
        print(f"{model}: {status}")
