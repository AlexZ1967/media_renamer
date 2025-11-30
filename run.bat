@echo off
REM Портативный запуск программы Media File Renamer (Windows)
REM Автоматически активирует виртуальное окружение и запускает программу

setlocal enabledelayedexpansion

REM Получить директорию скрипта
set PROJECT_DIR=%~dp0
cd /d "%PROJECT_DIR%"

REM Проверить, существует ли виртуальное окружение
if not exist "%PROJECT_DIR%venv" (
    echo ❌ Ошибка: виртуальное окружение не найдено!
    echo Пожалуйста, запустите сначала: setup.bat
    pause
    exit /b 1
)

REM Активировать виртуальное окружение
call "%PROJECT_DIR%venv\Scripts\activate.bat"

REM Запустить программу с переданными аргументами
python main.py %*

endlocal
