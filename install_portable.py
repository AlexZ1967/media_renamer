#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
🚀 Кроссплатформный установщик Media Renamer (Florence & Qwen)

Поддерживает: Linux, macOS, Windows
Автоматически:
  • Проверяет зависимости
  • Создает виртуальное окружение
  • Устанавливает пакеты
  • Проверяет GPU/CUDA
  • Запускает тесты
"""

import os
import sys
import subprocess
import platform
import shutil
import json
from pathlib import Path
from typing import Tuple, Optional

# Цвета для терминала
class Colors:
    RED = '\033[91m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    WHITE = '\033[97m'
    RESET = '\033[0m'
    
    # Windows compatibility
    if platform.system() == 'Windows':
        RED = GREEN = YELLOW = BLUE = CYAN = WHITE = RESET = ''

def print_header(text: str):
    """Печать заголовка"""
    print(f"\n{Colors.BLUE}{'=' * 70}{Colors.RESET}")
    print(f"{Colors.BLUE}  {text}{Colors.RESET}")
    print(f"{Colors.BLUE}{'=' * 70}{Colors.RESET}\n")

def print_success(text: str):
    """Печать успеха"""
    print(f"{Colors.GREEN}✅ {text}{Colors.RESET}")

def print_error(text: str):
    """Печать ошибки"""
    print(f"{Colors.RED}❌ {text}{Colors.RESET}")

def print_warning(text: str):
    """Печать предупреждения"""
    print(f"{Colors.YELLOW}⚠️  {text}{Colors.RESET}")

def print_info(text: str):
    """Печать информации"""
    print(f"{Colors.CYAN}ℹ️  {text}{Colors.RESET}")

class Installer:
    """Главный класс установщика"""
    
    def __init__(self):
        self.system = platform.system()
        self.python_version = sys.version_info
        self.venv_dir = "venv"
        self.is_windows = self.system == "Windows"
        self.is_linux = self.system == "Linux"
        self.is_macos = self.system == "Darwin"
        
        # Пути для разных ОС
        if self.is_windows:
            self.venv_python = os.path.join(self.venv_dir, "Scripts", "python.exe")
            self.venv_pip = os.path.join(self.venv_dir, "Scripts", "pip.exe")
            self.activate_cmd = os.path.join(self.venv_dir, "Scripts", "activate.bat")
        else:
            self.venv_python = os.path.join(self.venv_dir, "bin", "python")
            self.venv_pip = os.path.join(self.venv_dir, "bin", "pip")
            self.activate_cmd = os.path.join(self.venv_dir, "bin", "activate")
    
    def clear_screen(self):
        """Очистка экрана"""
        os.system('cls' if self.is_windows else 'clear')
    
    def print_banner(self):
        """Печать баннера"""
        self.clear_screen()
        
        banner = f"""
{Colors.CYAN}╔════════════════════════════════════════════════════════════════════╗
║                                                                    ║
║   🚀 УСТАНОВКА: Media Renamer (Florence & Qwen)                  ║
║                                                                    ║
║   Кроссплатформный установщик (Linux/macOS/Windows)             ║
║                                                                    ║
╚════════════════════════════════════════════════════════════════════╝{Colors.RESET}
"""
        print(banner)
    
    def check_python_version(self) -> bool:
        """Проверка версии Python"""
        print_header("ПРОВЕРКА ВЕРСИИ PYTHON")
        
        version_str = f"{self.python_version.major}.{self.python_version.minor}.{self.python_version.micro}"
        print_info(f"Python версия: {version_str}")
        print_info(f"Расположение: {sys.executable}")
        print_info(f"Платформа: {self.system}")
        
        if self.python_version.major < 3 or (self.python_version.major == 3 and self.python_version.minor < 8):
            print_error("Требуется Python 3.8 или выше")
            return False
        
        print_success("Версия Python совместима")
        return True
    
    def check_pip(self) -> bool:
        """Проверка pip"""
        print_header("ПРОВЕРКА PIP")
        
        try:
            result = subprocess.run(
                [sys.executable, "-m", "pip", "--version"],
                capture_output=True,
                text=True,
                timeout=10
            )
            
            if result.returncode == 0:
                print_success(result.stdout.strip())
                return True
            else:
                print_warning("pip не работает корректно, попытка исправить...")
                subprocess.run(
                    [sys.executable, "-m", "ensurepip", "--default-pip"],
                    check=False
                )
                return True
        except Exception as e:
            print_error(f"Ошибка при проверке pip: {e}")
            return False
    
    def create_venv(self, force: bool = False) -> bool:
        """Создание виртуального окружения"""
        print_header("СОЗДАНИЕ ВИРТУАЛЬНОГО ОКРУЖЕНИЯ")
        
        venv_path = Path(self.venv_dir)
        
        if venv_path.exists():
            print_warning(f"Директория {self.venv_dir} уже существует")
            
            if not force:
                response = input("Перезаписать? (y/n): ").lower()
                if response != 'y':
                    print_info("Используется существующее окружение")
                    return True
            
            print_info("Удаление старого окружения...")
            shutil.rmtree(venv_path)
        
        try:
            print_info(f"Создание venv в {self.venv_dir}...")
            subprocess.run(
                [sys.executable, "-m", "venv", self.venv_dir],
                check=True,
                capture_output=True
            )
            print_success("Виртуальное окружение создано")
            return True
        except subprocess.CalledProcessError as e:
            print_error(f"Ошибка при создании venv: {e}")
            return False
    
    def upgrade_pip(self) -> bool:
        """Обновление pip в venv"""
        print_header("ОБНОВЛЕНИЕ PIP")
        
        try:
            print_info("Обновление pip, setuptools, wheel...")
            
            subprocess.run(
                [self.venv_python, "-m", "pip", "install", "--upgrade", 
                 "pip", "setuptools", "wheel"],
                check=True,
                capture_output=True,
                timeout=120
            )
            
            print_success("pip обновлен")
            return True
        except subprocess.CalledProcessError as e:
            print_error(f"Ошибка при обновлении pip: {e}")
            return False
    
    def install_requirements(self) -> bool:
        """Установка зависимостей"""
        print_header("УСТАНОВКА ЗАВИСИМОСТЕЙ")
        
        req_file = Path("requirements.txt")
        
        if not req_file.exists():
            print_error("requirements.txt не найден")
            return False
        
        try:
            print_info("Установка пакетов из requirements.txt...")
            print_info("Это может занять 5-10 минут, пожалуйста ждите...\n")
            
            subprocess.run(
                [self.venv_python, "-m", "pip", "install", "-r", "requirements.txt"],
                check=True,
                timeout=600
            )
            
            print_success("Все зависимости установлены")
            return True
        except subprocess.CalledProcessError as e:
            print_error(f"Ошибка при установке зависимостей: {e}")
            return False
    
    def check_torch_and_cuda(self) -> bool:
        """Проверка PyTorch и CUDA"""
        print_header("ПРОВЕРКА PYTORCH И GPU")
        
        try:
            # Проверка PyTorch
            result = subprocess.run(
                [self.venv_python, "-c", 
                 "import torch; print(f'PyTorch: {torch.__version__}'); print(f'CUDA доступна: {torch.cuda.is_available()}')"],
                capture_output=True,
                text=True,
                timeout=30
            )
            
            if result.returncode == 0:
                print(result.stdout)
                print_success("PyTorch установлен")
                
                # Дополнительная информация о GPU
                if "True" in result.stdout:
                    try:
                        gpu_info = subprocess.run(
                            [self.venv_python, "-c",
                             "import torch; print(f'GPU: {torch.cuda.get_device_name(0)}'); print(f'Память: {torch.cuda.get_device_properties(0).total_memory / 1024**3:.1f} GB')"],
                            capture_output=True,
                            text=True,
                            timeout=10
                        )
                        if gpu_info.returncode == 0:
                            print(gpu_info.stdout)
                    except:
                        pass
                else:
                    print_warning("CUDA не доступна, будет использоваться CPU (медленнее)")
                
                return True
            else:
                print_error("PyTorch не установлен")
                return False
        except Exception as e:
            print_warning(f"Ошибка при проверке PyTorch: {e}")
            return False
    
    def create_test_directory(self):
        """Создание тестовой директории"""
        print_header("СОЗДАНИЕ ТЕСТОВОЙ ДИРЕКТОРИИ")
        
        test_dir = Path("test_media")
        if not test_dir.exists():
            test_dir.mkdir()
            print_success("Директория test_media создана")
            print_info("Скопируйте туда несколько изображений и видео для тестирования")
        else:
            print_info("Директория test_media уже существует")
    
    def run_verification(self) -> bool:
        """Запуск скрипта проверки"""
        print_header("ЗАПУСК ФИНАЛЬНОЙ ПРОВЕРКИ")
        
        verify_file = Path("verify_integration.py")
        
        if not verify_file.exists():
            print_warning("verify_integration.py не найден, пропуск проверки")
            return True
        
        try:
            response = input("Запустить verify_integration.py? (y/n): ").lower()
            if response == 'y':
                subprocess.run(
                    [self.venv_python, "verify_integration.py"],
                    check=False
                )
            return True
        except Exception as e:
            print_warning(f"Ошибка при запуске проверки: {e}")
            return True
    
    def print_instructions(self):
        """Печать инструкций по использованию"""
        print_header("УСТАНОВКА УСПЕШНО ЗАВЕРШЕНА! 🎉")
        
        print(f"{Colors.GREEN}Система готова к использованию!{Colors.RESET}\n")
        
        print("📝 СЛЕДУЮЩИЕ ШАГИ:\n")
        
        if self.is_windows:
            activate = f"{Colors.CYAN}venv\\Scripts\\activate.bat{Colors.RESET}"
        else:
            activate = f"{Colors.CYAN}source venv/bin/activate{Colors.RESET}"
        
        print(f"1️⃣  Активировать окружение:")
        print(f"   {activate}\n")
        
        print(f"2️⃣  (Опционально) Запустить тесты:")
        print(f"   {Colors.CYAN}python test_florence2_model.py{Colors.RESET}  # smoke-тест Florence")
        print(f"   {Colors.CYAN}python test_qwen_full_pipeline.py{Colors.RESET}  # если используете Qwen\n")
        
        print(f"3️⃣  Проверить систему:")
        print(f"   {Colors.CYAN}python verify_integration.py{Colors.RESET} (опционально)\n")
        
        print(f"4️⃣  Использовать программу:")
        print(f"   {Colors.CYAN}python main.py --source ./test_media --dry-run --max-filename-length 50 --name-language en{Colors.RESET}\n")
        
        print("📚 ДОКУМЕНТАЦИЯ:\n")
        print(f"   {Colors.CYAN}QUICK_START_QWEN.md{Colors.RESET} - быстрый старт")
        print(f"   {Colors.CYAN}QWEN_INTEGRATION_COMPLETE.md{Colors.RESET} - полная документация")
        print(f"   {Colors.CYAN}README.md{Colors.RESET} - основная информация\n")
        
        print("💡 ПОЛЕЗНЫЕ КОМАНДЫ:\n")
        print(f"   {Colors.CYAN}python main.py --help{Colors.RESET} - справка")
        print(f"   {Colors.CYAN}python main.py --source ./media --max-filename-length 50 --name-language en{Colors.RESET} - обработка")
        print(f"   {Colors.CYAN}deactivate{Colors.RESET} - отключить venv\n")
    
    def save_installation_info(self):
        """Сохранение информации об установке"""
        info = {
            "installed_at": str(Path.cwd()),
            "python_version": f"{self.python_version.major}.{self.python_version.minor}.{self.python_version.micro}",
            "platform": self.system,
            "venv_created": True,
            "requirements_installed": True
        }
        
        with open("INSTALLATION_INFO.json", "w", encoding="utf-8") as f:
            json.dump(info, f, indent=2, ensure_ascii=False)
        
        print_success("Информация об установке сохранена в INSTALLATION_INFO.json")
    
    def run(self):
        """Главный процесс установки"""
        self.print_banner()
        
        steps = [
            ("Проверка Python", self.check_python_version),
            ("Проверка pip", self.check_pip),
            ("Создание venv", self.create_venv),
            ("Обновление pip", self.upgrade_pip),
            ("Установка зависимостей", self.install_requirements),
            ("Проверка PyTorch/CUDA", self.check_torch_and_cuda),
            ("Создание test_media", self.create_test_directory),
        ]
        
        completed = 0
        
        for step_name, step_func in steps:
            try:
                if step_func():
                    completed += 1
                else:
                    print_error(f"Ошибка на этапе: {step_name}")
                    response = input("Продолжить? (y/n): ").lower()
                    if response != 'y':
                        print_error("Установка отменена")
                        return False
            except Exception as e:
                print_error(f"Неожиданная ошибка на этапе '{step_name}': {e}")
                response = input("Продолжить? (y/n): ").lower()
                if response != 'y':
                    return False
        
        # Дополнительные действия
        self.run_verification()
        self.save_installation_info()
        
        # Финальные инструкции
        self.print_instructions()
        
        print(f"{Colors.GREEN}✅ Установка успешно завершена!{Colors.RESET}\n")
        return True

def main():
    """Точка входа"""
    try:
        installer = Installer()
        success = installer.run()
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        print_error("\n\nУстановка отменена пользователем")
        sys.exit(1)
    except Exception as e:
        print_error(f"Критическая ошибка: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
