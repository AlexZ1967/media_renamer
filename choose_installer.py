#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
🎯 ИНТЕРАКТИВНОЕ РУКОВОДСТВО ПО ВЫБОРУ УСТАНОВЩИКА

Помогает пользователю выбрать нужный установщик в зависимости от ОС
"""

import platform
import subprocess
import sys

def print_menu():
    """Печать главного меню"""
    print("\n" + "="*70)
    print("🚀 ВЫБОР СПОСОБА УСТАНОВКИ Media Renamer with Qwen2.5-VL")
    print("="*70)
    print()
    
    system = platform.system()
    
    if system == "Windows":
        print("📍 Обнаружена ОС: WINDOWS")
        print()
        print("Рекомендуемые способы установки (по рейтингу):")
        print()
        print("  1️⃣  install.bat (РЕКОМЕНДУЕТСЯ)")
        print("     Оптимизирован специально для Windows")
        print("     Просто дважды кликните на файл!")
        print()
        print("  2️⃣  python setup.py")
        print("     Автоматический выбор установщика")
        print("     Откройте CMD/PowerShell и введите эту команду")
        print()
        print("  3️⃣  python install_portable.py")
        print("     Универсальный резервный вариант")
        print("     Используйте если батник не работает")
        print()
        
    elif system == "Darwin":
        print("📍 Обнаружена ОС: macOS")
        print()
        print("Рекомендуемые способы установки (по рейтингу):")
        print()
        print("  1️⃣  ./install.sh (РЕКОМЕНДУЕТСЯ)")
        print("     Оптимизирован для macOS")
        print()
        print("     chmod +x install.sh")
        print("     ./install.sh")
        print()
        print("  2️⃣  python setup.py")
        print("     Автоматический выбор установщика")
        print()
        print("  3️⃣  python install_portable.py")
        print("     Универсальный резервный вариант")
        print()
        
    elif system == "Linux":
        print("📍 Обнаружена ОС: LINUX")
        print()
        print("Рекомендуемые способы установки (по рейтингу):")
        print()
        print("  1️⃣  ./install.sh (РЕКОМЕНДУЕТСЯ)")
        print("     Оптимизирован для Linux")
        print()
        print("     chmod +x install.sh")
        print("     ./install.sh")
        print()
        print("  2️⃣  python setup.py")
        print("     Автоматический выбор установщика")
        print()
        print("  3️⃣  python install_portable.py")
        print("     Универсальный резервный вариант")
        print()
        
    else:
        print("⚠️  Неизвестная ОС, доступны все способы:")
        print()
        print("  1️⃣  python setup.py (РЕКОМЕНДУЕТСЯ)")
        print("     Автоматический выбор для вашей ОС")
        print()
        print("  2️⃣  python install_portable.py")
        print("     Универсальный вариант")
        print()
    
    print("="*70)
    print()

def main():
    """Главная функция"""
    try:
        print_menu()
        
        # Если есть аргумент --auto, запустить автоматически
        if len(sys.argv) > 1 and sys.argv[1] == "--auto":
            print("▶️  Запуск в автоматическом режиме...")
            subprocess.run([sys.executable, "setup.py"])
        else:
            print("💡 Совет: запустите одну из команд выше для установки")
            print("        или введите: python choose_installer.py --auto")
            print()
    
    except KeyboardInterrupt:
        print("\n\n⚠️  Отменено пользователем")
        sys.exit(0)

if __name__ == "__main__":
    main()
