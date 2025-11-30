"""
Примеры использования Media File Renamer
"""

# Пример 1: Простой запуск с сухим прогоном
# python main.py --source /path/to/media --dry-run

# Пример 2: Обработка с логированием
# python main.py --source /path/to/media --output-log operations.json

# Пример 3: Использование нескольких потоков
# python main.py --source /path/to/media --max-workers 8

# Пример 4: Обработка на GPU (если доступен)
# python main.py --source /path/to/media --device cuda

# Пример 5: Использование CPU для обработки
# python main.py --source /path/to/media --device cpu

# Пример 6: Полная обработка с выходом данных
# python main.py -s /path/to/media -w 4 -l my_log.json

print("""
=================================================================
Media File Renamer - Примеры использования
=================================================================

1. СУХОЙ ПРОГОН (без изменений):
   python main.py --source /path/to/media --dry-run
   
   Полезно для проверки того, какие названия будут назначены
   файлам без их фактического переименования.

2. РЕАЛЬНАЯ ОБРАБОТКА:
   python main.py --source /path/to/media
   
   Переименует все медиа файлы в директории на основе описаний.

3. ОБРАБОТКА С НЕСКОЛЬКИМИ ПОТОКАМИ:
   python main.py --source /path/to/media --max-workers 8
   
   Использует 8 параллельных потоков для ускорения обработки.
   
4. СОХРАНЕНИЕ ЛОГОВ В ФАЙЛ:
   python main.py --source /path/to/media --output-log ops.json
   
   Сохраняет детальный лог всех операций в JSON файл.

5. ИСПОЛЬЗОВАНИЕ GPU:
   python main.py --source /path/to/media --device cuda
   
   Использует NVIDIA GPU (если доступна) для более быстрой обработки.

6. ИСПОЛЬЗОВАНИЕ CPU:
   python main.py --source /path/to/media --device cpu
   
   Явно использует CPU для обработки.

=================================================================
ТРЕБОВАНИЯ
=================================================================

- Python 3.8+
- Установленные зависимости: pip install -r requirements.txt
- Для GPU обработки: CUDA 11.0+ и NVIDIA GPU

=================================================================
СТРУКТУРА LOGОВ
=================================================================

Логи сохраняются в формате JSON с следующей структурой:

[
  {
    "timestamp": "2025-11-27T10:30:45.123456",
    "old_name": "IMG_1234.jpg",
    "new_name": "cat_playing_with_yarn.jpg",
    "description": "cat playing with yarn",
    "file_type": "image",
    "success": true,
    "error": null
  },
  ...
]

=================================================================
СОВЕТЫ ПО ИСПОЛЬЗОВАНИЮ
=================================================================

1. Всегда сначала выполните сухой прогон:
   python main.py --source /path/to/media --dry-run

2. Используйте --max-workers 2-4 для SSD и 1-2 для HDD
   
3. Сохраняйте логи для отслеживания изменений:
   python main.py --source /path/to/media --output-log log.json

4. Для больших коллекций видео используйте GPU (--device cuda)

5. Экспериментируйте с длиной описаний в config.py (MAX_DESCRIPTION_LENGTH)

=================================================================
""")
