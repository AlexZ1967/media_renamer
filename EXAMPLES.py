"""
Примеры конфигурации для различных сценариев использования
"""

# ========================================================================
# Пример 1: Обработка большой коллекции с GPU
# ========================================================================
EXAMPLE_1 = """
# config.py для обработки больших коллекций на GPU

FLORENCE_MODEL_ID = "microsoft/Florence-2-large"  # Большая модель для качества
DEVICE = "cuda"                                    # Использовать GPU
MAX_WORKERS = 8                                    # 8 параллельных потоков
VIDEO_FRAME_SAMPLE_RATE = 10                       # Извлекаем каждый 10-й кадр
MAX_DESCRIPTION_LENGTH = 120                       # Более длинные описания

# Запуск:
# python main.py --source /path/to/large_collection --max-workers 8 --device cuda
"""

# ========================================================================
# Пример 2: Обработка на CPU (без GPU)
# ========================================================================
EXAMPLE_2 = """
# config.py для обработки на CPU

FLORENCE_MODEL_ID = "microsoft/Florence-2-base"   # Меньшая модель для CPU
DEVICE = "cpu"                                     # Использовать CPU
MAX_WORKERS = 2                                    # 2 потока для CPU
VIDEO_FRAME_SAMPLE_RATE = 5                       # Стандартная частота
MAX_DESCRIPTION_LENGTH = 80                       # Коротче для быстроты

# Запуск:
# python main.py --source /path/to/media --max-workers 2 --device cpu
"""

# ========================================================================
# Пример 3: Быстрая обработка (приоритет скорость)
# ========================================================================
EXAMPLE_3 = """
# config.py для быстрой обработки

FLORENCE_MODEL_ID = "microsoft/Florence-2-base"   # Быстрая базовая модель
DEVICE = "cuda" if torch.cuda.is_available() else "cpu"
MAX_WORKERS = 16                                   # Много параллельных задач
VIDEO_FRAME_SAMPLE_RATE = 20                       # Редкие кадры из видео
MAX_DESCRIPTION_LENGTH = 50                        # Короткие названия

# Запуск:
# python main.py --source /path/to/media --max-workers 16 --dry-run
"""

# ========================================================================
# Пример 4: Качественная обработка (приоритет качество)
# ========================================================================
EXAMPLE_4 = """
# config.py для качественной обработки

FLORENCE_MODEL_ID = "microsoft/Florence-2-large"  # Лучшая качественность
DEVICE = "cuda"
MAX_WORKERS = 4                                    # Меньше потоков для стабильности
VIDEO_FRAME_SAMPLE_RATE = 2                       # Много кадров из видео
MAX_DESCRIPTION_LENGTH = 150                      # Длинные подробные описания

# Запуск:
# python main.py --source /path/to/media --max-workers 4 \\
#   --output-log detailed_log.json
"""

# ========================================================================
# Пример 5: Обработка конкретной директории с логированием
# ========================================================================
EXAMPLE_5 = """
# Сценарий: Переименование фотографий из отпуска

# Команда:
python main.py \\
    --source ~/Photos/Vacation2024 \\
    --max-workers 4 \\
    --output-log vacation_log.json \\
    --dry-run

# Дождитесь результатов, проверьте в vacation_log.json
# Если все хорошо, запустите без --dry-run:

python main.py \\
    --source ~/Photos/Vacation2024 \\
    --max-workers 4 \\
    --output-log vacation_log.json
"""

# ========================================================================
# Пример 6: Пакетная обработка нескольких директорий
# ========================================================================
EXAMPLE_6 = """
#!/bin/bash
# Скрипт batch_process.sh для обработки нескольких папок

directories=(
    "/path/to/collection1"
    "/path/to/collection2"
    "/path/to/collection3"
)

for dir in "${directories[@]}"; do
    echo "Processing: $dir"
    python main.py \\
        --source "$dir" \\
        --max-workers 4 \\
        --output-log "${dir}/rename_log.json"
    echo "Completed: $dir"
    echo "---"
done

echo "All directories processed!"

# Использование:
# chmod +x batch_process.sh
# ./batch_process.sh
"""

# ========================================================================
# Пример 7: Интеграция с расписанием (cron на Linux)
# ========================================================================
EXAMPLE_7 = """
# Добавить в crontab (crontab -e):

# Ежедневная обработка новых файлов в Downloads в 2 часа ночи
0 2 * * * cd ~/project/renamer && python main.py --source ~/Downloads \\
    --max-workers 2 --output-log ~/logs/daily_$(date +\\%Y-\\%m-\\%d).json

# Еженедельная обработка основной коллекции в воскресенье
0 3 * * 0 cd ~/project/renamer && python main.py \\
    --source ~/Photos/Main --max-workers 8 --device cuda \\
    --output-log ~/logs/weekly_$(date +\\%Y-w\\%V).json
"""

# ========================================================================
# Пример 8: Мониторинг директории (watch mode)
# ========================================================================
EXAMPLE_8 = """
#!/bin/bash
# watch_and_process.sh - автоматическая обработка новых файлов

SOURCE_DIR="$1"
INTERVAL="300"  # Проверять каждые 5 минут

if [ -z "$SOURCE_DIR" ]; then
    echo "Usage: ./watch_and_process.sh /path/to/monitor"
    exit 1
fi

echo "Watching: $SOURCE_DIR"

while true; do
    # Находим файлы, измененные в последние 5 минут
    find "$SOURCE_DIR" -type f -mmin -5 | while read file; do
        echo "New file detected: $file"
        python main.py --source "$SOURCE_DIR" --dry-run
    done
    
    sleep $INTERVAL
done

# Использование:
# chmod +x watch_and_process.sh
# ./watch_and_process.sh ~/Downloads
"""

if __name__ == '__main__':
    print(__doc__)
    print("\n" + "="*70)
    print("ПРИМЕРЫ КОНФИГУРАЦИИ И ИСПОЛЬЗОВАНИЯ")
    print("="*70)
    print(EXAMPLE_1)
    print("\n" + "="*70)
    print(EXAMPLE_2)
    print("\n" + "="*70)
    print(EXAMPLE_3)
