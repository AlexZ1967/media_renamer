#!/bin/bash
# Портативная установка проекта Media File Renamer
# Автоматически создаёт виртуальное окружение и устанавливает зависимости

set -e

echo "🚀 Инициализация портативного окружения Media File Renamer..."

# Получить директорию скрипта
PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

cd "$PROJECT_DIR"

echo "📁 Директория проекта: $PROJECT_DIR"

# Проверить наличие Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Ошибка: Python3 не найден в системе!"
    echo "Пожалуйста, установите Python 3.8+ перед запуском этого скрипта."
    exit 1
fi

PYTHON_VERSION=$(python3 --version)
echo "✓ Обнаружен: $PYTHON_VERSION"

# Удалить старое окружение, если существует
if [ -d "venv" ]; then
    echo "🗑️  Удаление старого виртуального окружения..."
    rm -rf venv
fi

# Создать новое виртуальное окружение
echo "📦 Создание виртуального окружения..."
python3 -m venv venv

# Активировать окружение
echo "⚙️  Активация окружения..."
source venv/bin/activate

# Обновить pip, setuptools, wheel
echo "📥 Обновление pip, setuptools, wheel..."
pip install --upgrade pip setuptools wheel > /dev/null 2>&1

# Установить зависимости
echo "📚 Установка зависимостей из requirements.txt..."
pip install -r requirements.txt

# Вывести сводку
echo ""
echo "✅ Установка завершена успешно!"
echo ""
echo "🎯 Далее вы можете использовать программу двумя способами:"
echo ""
echo "1️⃣  Портативный запуск (рекомендуется):"
echo "   ./run.sh --source ./test_media --model florence-base --dry-run"
echo ""
echo "2️⃣  Ручная активация окружения:"
echo "   source venv/bin/activate"
echo "   python main.py --source ./test_media --model florence-base --dry-run"
echo ""
echo "💡 Список доступных моделей:"
echo "   ./run.sh --list-models"
echo ""
echo "📖 Справка:"
echo "   ./run.sh --help"
echo ""
