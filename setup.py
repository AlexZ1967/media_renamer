#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
🔍 Платформо-зависимый установщик
Автоматически выбирает нужный скрипт установки для вашей ОС
"""

import os
import sys
import platform
import subprocess
from pathlib import Path

class PlatformDetector:
    """Детектор платформы и автоматический выбор установщика"""
    
    def __init__(self):
        self.system = platform.system()
        self.is_windows = self.system == "Windows"
        self.is_linux = self.system == "Linux"
        self.is_macos = self.system == "Darwin"
    
    def print_banner(self):
        """Печать баннера"""
        print("""
╔═══════════════════════════════════════════════════════════════╗
║                                                               ║
║   🔍 Платформо-зависимый установщик                         ║
║   Media Renamer with Qwen2.5-VL                             ║
║                                                               ║
║   Обнаружена платформа и запуск оптимального установщика... ║
║                                                               ║
╚═══════════════════════════════════════════════════════════════╝
""")
    
    def get_platform_info(self):
        """Получить информацию о платформе"""
        print(f"Операционная система: {self.system}")
        print(f"Архитектура: {platform.machine()}")
        print(f"Python версия: {sys.version.split()[0]}")
        print()
    
    def run_linux_macos(self):
        """Запустить установщик для Linux/macOS"""
        print("🐧 Использую установщик для Linux/macOS\n")
        
        install_script = Path("install.sh")
        
        if not install_script.exists():
            print("❌ ОШИБКА: install.sh не найден!")
            print("   Убедитесь, что вы находитесь в корневой папке проекта")
            return False
        
        try:
            # Сделать скрипт исполняемым
            os.chmod("install.sh", 0o755)
            
            # Запустить скрипт
            result = subprocess.run(["bash", "install.sh"], check=False)
            return result.returncode == 0
        except Exception as e:
            print(f"❌ Ошибка при запуске install.sh: {e}")
            return False
    
    def run_windows(self):
        """Запустить установщик для Windows"""
        print("🪟 Использую установщик для Windows\n")
        
        install_script = Path("install.bat")
        
        if not install_script.exists():
            print("❌ ОШИБКА: install.bat не найден!")
            print("   Убедитесь, что вы находитесь в корневой папке проекта")
            return False
        
        try:
            # Запустить скрипт
            result = subprocess.run(["cmd", "/c", "install.bat"], check=False)
            return result.returncode == 0
        except Exception as e:
            print(f"❌ Ошибка при запуске install.bat: {e}")
            
            # Альтернативный способ
            print("\nПопытка запустить через PowerShell...")
            try:
                result = subprocess.run(
                    ["powershell", "-Command", f"& '.\\install.bat'"],
                    check=False
                )
                return result.returncode == 0
            except:
                print("❌ Не удалось запустить установщик")
                print("   Пожалуйста, запустите install.bat вручную")
                return False
    
    def run_portable(self):
        """Запустить универсальный Python установщик"""
        print("🖥️ Использую кроссплатформный Python установщик\n")
        
        install_script = Path("install_portable.py")
        
        if not install_script.exists():
            print("❌ ОШИБКА: install_portable.py не найден!")
            print("   Убедитесь, что вы находитесь в корневой папке проекта")
            return False
        
        try:
            result = subprocess.run([sys.executable, "install_portable.py"], check=False)
            return result.returncode == 0
        except Exception as e:
            print(f"❌ Ошибка при запуске install_portable.py: {e}")
            return False
    
    def run(self):
        """Главная функция"""
        self.print_banner()
        self.get_platform_info()
        
        # Проверить наличие скрипта установки для текущей ОС
        success = False
        
        if self.is_windows:
            install_bat = Path("install.bat")
            if install_bat.exists():
                success = self.run_windows()
            else:
                print("⚠️  install.bat не найден, использую Python установщик...\n")
                success = self.run_portable()
        
        elif self.is_linux or self.is_macos:
            install_sh = Path("install.sh")
            if install_sh.exists():
                success = self.run_linux_macos()
            else:
                print("⚠️  install.sh не найден, использую Python установщик...\n")
                success = self.run_portable()
        
        else:
            print(f"⚠️  Неизвестная ОС: {self.system}")
            print("   Пытаюсь использовать универсальный Python установщик...\n")
            success = self.run_portable()
        
        # Результат
        print()
        if success:
            print("✅ Установка успешно завершена!")
            print("\n📝 Следующие шаги:")
            print("   1. Активировать окружение: source venv/bin/activate")
            print("   2. Запустить тест: python test_qwen_full_pipeline.py")
            print("   3. Проверить систему: python verify_integration.py")
        else:
            print("❌ Установка завершилась с ошибкой")
            print("\n💡 Советы:")
            print("   • Убедитесь, что Python 3.8+ установлен")
            print("   • Проверьте интернет соединение")
            print("   • Запустите вручную: python install_portable.py")
        
        return success

def main():
    """Точка входа"""
    try:
        detector = PlatformDetector()
        success = detector.run()
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        print("\n\n❌ Установка отменена пользователем")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Критическая ошибка: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
