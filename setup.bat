@echo off
REM Портативная установка проекта Media File Renamer (Windows)
REM Автоматически создаёт виртуальное окружение и устанавливает зависимости

setlocal enabledelayedexpansion

echo 🚀 Инициализация портативного окружения Media File Renamer...

REM Получить директорию скрипта
set PROJECT_DIR=%~dp0
cd /d "%PROJECT_DIR%"

echo 📁 Директория проекта: %PROJECT_DIR%

REM Проверить наличие Python
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Ошибка: Python не найден в системе!
    echo Пожалуйста, установите Python 3.8+ перед запуском этого скрипта.
    echo Скачайте Python с: https://www.python.org/downloads/
    pause
    exit /b 1
)

for /f "tokens=*" %%i in ('python --version') do set PYTHON_VERSION=%%i
echo ✓ Обнаружен: %PYTHON_VERSION%

REM Удалить старое окружение, если существует
if exist "venv" (
    echo 🗑️  Удаление старого виртуального окружения...
    rmdir /s /q venv
)

REM Создать новое виртуальное окружение
echo 📦 Создание виртуального окружения...
python -m venv venv

REM Активировать окружение
echo ⚙️  Активация окружения...
call venv\Scripts\activate.bat

REM Обновить pip, setuptools, wheel
echo 📥 Обновление pip, setuptools, wheel...
python -m pip install --upgrade pip setuptools wheel

REM Установить зависимости
echo 📚 Установка зависимостей из requirements.txt...
pip install -r requirements.txt

REM Вывести сводку
echo.
echo ✅ Установка завершена успешно!
echo.
echo 🎯 Далее вы можете использовать программу двумя способами:
echo.
echo 1️⃣  Портативный запуск ^(рекомендуется^):
echo    run.bat --source ./test_media --model florence-base --dry-run
echo.
echo 2️⃣  Ручная активация окружения:
echo    venv\Scripts\activate.bat
echo    python main.py --source ./test_media --model florence-base --dry-run
echo.
echo 💡 Список доступных моделей:
echo    run.bat --list-models
echo.
echo 📖 Справка:
echo    run.bat --help
echo.
pause
