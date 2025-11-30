@echo off
REM ╔════════════════════════════════════════════════════════════════╗
REM ║                                                                ║
REM ║   🚀 УСТАНОВЩИК: Media Renamer with Qwen2.5-VL (Windows)    ║
REM ║                                                                ║
REM ║   Этот скрипт автоматически:                                  ║
REM ║   • Проверяет зависимости (Python 3.8+)                      ║
REM ║   • Создает виртуальное окружение (venv)                      ║
REM ║   • Устанавливает все Python пакеты                           ║
REM ║   • Проверяет GPU (CUDA)                                      ║
REM ║                                                                ║
REM ╚════════════════════════════════════════════════════════════════╝

setlocal enabledelayedexpansion

REM Проверка администратора
net session >nul 2>&1
if %errorLevel% neq 0 (
    echo.
    echo [!] ВНИМАНИЕ: Рекомендуется запустить скрипт с правами администратора
    echo     Нажмите Enter для продолжения или Ctrl+C для отмены...
    pause
)

cls

echo.
echo ╔════════════════════════════════════════════════════════════════╗
echo ║                                                                ║
echo ║   🚀 УСТАНОВКА: Media Renamer with Qwen2.5-VL               ║
echo ║                                                                ║
echo ╚════════════════════════════════════════════════════════════════╝
echo.

REM Проверка Python
echo [1/6] Проверка Python...
python --version >nul 2>&1
if %errorLevel% neq 0 (
    echo.
    echo [X] ОШИБКА: Python не найден!
    echo.
    echo     Загрузите Python отсюда: https://www.python.org/downloads/
    echo     Убедитесь, что вы выбрали "Add Python to PATH" при установке
    echo.
    pause
    exit /b 1
)

for /f "tokens=2" %%i in ('python --version 2^>^&1') do set PYTHON_VERSION=%%i
echo [OK] Python версия: %PYTHON_VERSION%

REM Проверка pip
echo.
echo [2/6] Проверка pip...
python -m pip --version >nul 2>&1
if %errorLevel% neq 0 (
    echo [!] pip не найден, установка...
    python -m ensurepip --default-pip
)
echo [OK] pip найден

REM Создание venv
echo.
echo [3/6] Создание виртуального окружения...
if exist venv (
    echo [!] Директория venv уже существует
    set /p OVERWRITE="Перезаписать? (y/n): "
    if /i "!OVERWRITE!"=="y" (
        echo Удаление старого окружения...
        rmdir /s /q venv
        python -m venv venv
    ) else (
        echo Используется существующее окружение
    )
) else (
    python -m venv venv
)
echo [OK] venv создано

REM Активация venv
echo.
echo [4/6] Активация виртуального окружения...
call venv\Scripts\activate.bat
if %errorLevel% neq 0 (
    echo [X] Ошибка при активации venv
    pause
    exit /b 1
)
echo [OK] venv активировано

REM Обновление pip
echo.
echo [5/6] Обновление pip, setuptools, wheel...
python -m pip install --upgrade pip setuptools wheel >nul 2>&1
echo [OK] pip обновлен

REM Установка зависимостей
echo.
echo [6/6] Установка зависимостей...
echo     Это может занять 5-10 минут, пожалуйста ждите...
echo.
if not exist requirements.txt (
    echo [X] ОШИБКА: requirements.txt не найден!
    pause
    exit /b 1
)
python -m pip install -r requirements.txt
if %errorLevel% neq 0 (
    echo.
    echo [X] ОШИБКА при установке зависимостей!
    echo     Проверьте интернет соединение и повторите попытку
    pause
    exit /b 1
)
echo [OK] Все зависимости установлены

REM Проверка GPU
echo.
echo ════════════════════════════════════════════════════════════════
echo ПРОВЕРКА GPU (ОПЦИОНАЛЬНО)
echo ════════════════════════════════════════════════════════════════
python -c "import torch; print('[OK] PyTorch версия:', torch.__version__); print('[INFO] CUDA доступна:', torch.cuda.is_available())" 2>nul
if %errorLevel% equ 0 (
    python -c "import torch; cuda=torch.cuda.is_available(); print('[OK] CUDA:', 'ДА' if cuda else 'НЕТ'); print('[INFO] Device:', torch.cuda.get_device_name(0) if cuda else 'CPU')" 2>nul
) else (
    echo [!] PyTorch не установлен полностью
)

REM Создание тестовой директории
echo.
if not exist test_media (
    echo Создание директории test_media...
    mkdir test_media
    echo [OK] Директория test_media создана
) else (
    echo [OK] Директория test_media уже существует
)

REM Финальная проверка (опционально)
echo.
set /p RUN_VERIFY="Запустить финальную проверку? (y/n): "
if /i "!RUN_VERIFY!"=="y" (
    echo.
    python verify_integration.py
)

REM Инструкции
echo.
echo ════════════════════════════════════════════════════════════════
echo ✅ УСТАНОВКА УСПЕШНО ЗАВЕРШЕНА!
echo ════════════════════════════════════════════════════════════════
echo.
echo 📝 СЛЕДУЮЩИЕ ШАГИ:
echo.
echo 1️⃣  Виртуальное окружение активировано!
echo    (Используйте: venv\Scripts\activate.bat)
echo.
echo 2️⃣  Запустить тест Qwen:
echo    python test_qwen_full_pipeline.py (опционально, если используете Qwen)
echo.
echo 3️⃣  Проверить систему:
echo    python verify_integration.py (опционально)
echo.
echo 4️⃣  Использовать программу:
echo    python main.py --source ./test_media --dry-run --max-filename-length 50 --name-language en
echo.
echo 📚 ДОКУМЕНТАЦИЯ:
echo.
echo    QUICK_START_QWEN.md - быстрый старт
echo    QWEN_INTEGRATION_COMPLETE.md - полная документация
echo    README.md - основная информация
echo.
echo 💡 СОВЕТЫ:
echo.
echo    • Скопируйте изображения/видео в папку test_media
echo    • Используйте --dry-run для проверки перед реальной обработкой
echo    • Для активации venv в будущем запустите: venv\Scripts\activate.bat
echo    • Для отключения venv: deactivate
echo.
echo ════════════════════════════════════════════════════════════════
echo.
pause
