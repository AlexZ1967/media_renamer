# Инструкция по инициализации проекта

## Быстрый старт

### 1. Установка зависимостей

```bash
pip install -r requirements.txt
```

### 2. Подготовка тестовых файлов

Создайте директорию `test_media` с несколькими изображениями и видео для тестирования:

```bash
mkdir test_media
# Скопируйте сюда несколько .jpg, .png, .mp4 файлов
```

### 3. Первый запуск (сухой прогон)

```bash
python main.py --source ./test_media --dry-run
```

Это покажет, какие названия будут назначены файлам без их фактического переименования.

### 4. Реальная обработка

```bash
python main.py --source ./test_media --max-workers 2
```

## Требования

- **Python**: 3.8+
- **GPU** (опционально): NVIDIA GPU с CUDA 11.0+ для ускорения
- **Место на диске**: Примерно 10-15 GB для модели Florence и кэша

## Установка на разных платформах

### Linux/macOS

```bash
python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

### Windows

```bash
python -m venv venv
venv\Scripts\activate
pip install --upgrade pip
pip install -r requirements.txt
```

## Проверка установки

Убедитесь, что все зависимости установлены:

```bash
python -c "import torch; import transformers; import cv2; print('All dependencies installed!')"
```

## Использование в VS Code

1. Откройте проект в VS Code
2. В терминале VS Code (Ctrl+`) выполните: `pip install -r requirements.txt`
3. Нажмите F5 для запуска с отладкой или используйте Terminal -> Run Task

## Параметры командной строки

- `-s, --source` [ОБЯЗАТЕЛЬНЫЙ] Путь к директории с медиа файлами
- `-w, --max-workers` Количество потоков (по умолчанию: 2)
- `--dry-run` Режим имитации без переименования
- `-l, --output-log` Путь к файлу логов (по умолчанию: rename_log.json)
- `--device` Устройство обработки: cuda или cpu (по умолчанию: cuda)

## Примеры

### Обработка с проверкой логов

```bash
python main.py --source /path/to/media --output-log results.json
```

### Использование CPU

```bash
python main.py --source /path/to/media --device cpu
```

### Использование 8 потоков на GPU

```bash
python main.py --source /path/to/media --max-workers 8 --device cuda
```

## Структура проекта

```
renamer/
├── main.py              # Точка входа приложения
├── config.py            # Конфигурация и константы
├── florence_model.py    # Работа с моделью Florence
├── media_processor.py   # Обработка изображений и видео
├── renamer.py           # Логика переименования файлов
├── logger.py            # Система логирования
├── test_renamer.py      # Юнит-тесты
├── requirements.txt     # Зависимости Python
├── README.md            # Описание проекта
├── USAGE.py             # Примеры использования
└── .vscode/
    ├── launch.json      # Конфигурация отладки
    └── tasks.json       # VS Code tasks
```

## Выполнение тестов

```bash
python -m pytest test_renamer.py -v
```

или

```bash
python -m unittest test_renamer.py -v
```

## Устранение проблем

### Модель не загружается

Убедитесь, что у вас достаточно места на диске и есть подключение к интернету.

### Медленная обработка видео

Рекомендуется использовать GPU (`--device cuda`) или уменьшить `--max-workers`.

### Ошибки CUDA

Если у вас установлена CUDA, но возникают ошибки, попробуйте `--device cpu`.

## Лицензия

MIT

## Автор

Проект создан для автоматического переименования медиа файлов с помощью Florence.
