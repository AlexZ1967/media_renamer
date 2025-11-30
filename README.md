# 🎬 Media File Renamer with Florence & Qwen

**Автоматическое описание и переименование изображений и видео с использованием AI моделей**

> 🎉 **ОБНОВЛЕНИЕ**: Qwen2.5-VL полностью интегрирован и протестирован! [Подробнее](QWEN_INTEGRATION_COMPLETE.md)

## ✨ Основные возможности

- 🤖 **Описание изображений** с помощью современных AI моделей (Qwen2.5-VL ✅, Florence-2, BLIP-2, LLaVA и др.)
- 📝 **Автоматическое переименование** файлов на основе содержимого
- 🎬 **Поддержка видео** — извлекает кадры и описывает их
- 🚀 **Параллельная обработка** — быстро обрабатывает большие коллекции
- 🔒 **Безопасный режим** — сухой прогон перед реальными изменениями
- 📊 **Подробное логирование** — все операции записываются в JSON
- 🌐 **Поддержка облачных API** — Google Gemini, Mistral Pixtral
- 💻 **Портативная установка** — всё необходимое (включая Python) в одной папке
- 🔠 **Настройка имен** — лимиты длины, мягкий буфер и выбор языка (en/ru/ru-translit; Florence использует только en)

## 🎯 Быстрый старт (2 минуты)

> ⚡ **НОВОЕ!** Портабельные установщики для всех платформ

### 🐧 Linux / macOS

```bash
# 1. Клонировать репозиторий
git clone <url>
cd renamer

# 2. Запустить установщик (автоматический)
chmod +x install.sh
./install.sh

# 3. Всё готово! Используйте программу
python main.py --source ./test_media --dry-run
```

### 🪟 Windows

```cmd
# 1. Загрузить проект

# 2. Открыть CMD/PowerShell в папке проекта

# 3. Запустить установщик (автоматический):
install.bat

# 4. Всё готово! Используйте программу
python main.py --source ./test_media --dry-run
```

### 🖥️ Универсальный способ (любая платформа)

```bash
# Работает на Linux, macOS и Windows
python install_portable.py
```

**👉 Подробное руководство установки: [PORTABLE_INSTALLATION.md](PORTABLE_INSTALLATION.md)**

**👉 Краткая инструкция: [INSTALLATION_QUICK.md](INSTALLATION_QUICK.md)**

## 📖 Примеры использования

```bash
# Список доступных моделей
./run.sh --list-models

# Проверка перед обработкой (сухой прогон)
./run.sh --source ./my_photos --model florence-base --dry-run

# Реальная обработка
./run.sh --source ./my_photos --model florence-base --max-workers 4

# С сохранением логов
./run.sh --source ./my_photos --output-log results.json

# Управление длиной и языком имен
./run.sh --source ./my_photos --max-filename-length 50 --filename-length-buffer 10 --name-language en
# Язык имен: en | ru | ru-translit (Florence поддерживает только en, при ru/ru-translit переключится на en)

# На CPU (для слабых GPU)
./run.sh --source ./my_photos --device cpu --model florence-base
```

## 🏗️ Архитектура проекта

```
renamer/
├── venv/                    # Виртуальное окружение с Python и библиотеками
├── setup.sh / setup.bat     # Скрипты установки (Linux/macOS/Windows)
├── run.sh / run.bat         # Портативный запуск программы
├── main.py                  # Основной скрипт
├── florence_model.py        # Работа с моделью Florence
├── api_models.py            # Облачные API модели
├── open_models.py           # Открытые VLM модели
├── media_processor.py       # Обработка изображений и видео
├── renamer.py               # Логика переименования
├── logger.py                # Логирование операций
├── config.py                # Конфигурация и константы
├── requirements.txt         # Список зависимостей
├── test_media/              # Папка с тестовыми изображениями
├── PORTABLE_GUIDE.md        # Подробное руководство по портативной установке
├── QWEN_VL_STATUS.md        # Статус проблем с Qwen-VL
├── VENV_SETUP.md            # Информация о виртуальном окружении
└── README.md                # Этот файл
```

## 🔧 Требования

### Минимальные

- **Python** 3.8+ (автоматически устанавливается в venv)
- **Память RAM** 8+ ГБ
- **Дисковое пространство** 20+ ГБ (для моделей)

### Для GPU ускорения

- **NVIDIA GPU** с поддержкой CUDA 11.8+
- **CUDA Toolkit** (опционально, PyTorch включает CUDA runtime)

## 📚 Доступные модели

### Локальные (без интернета)

| Модель | Размер | Скорость | Качество | Команда |
|--------|--------|----------|----------|---------|
| **Florence-base** | 1.5 GB | ⚡⚡⚡ | ⭐⭐⭐ | `--model florence-base` |
| Florence-large | 5 GB | ⚡⚡ | ⭐⭐⭐⭐ | `--model florence-large` |
| BLIP-2 | 12 GB | ⚡⚡ | ⭐⭐⭐⭐ | `--model blip-2` |
| LLaVA-1.5 | 15 GB | ⚡⚡⚡ | ⭐⭐⭐⭐ | `--model llava-1.5` |
| Qwen-VL | 14 GB | ⚡⚡⚡ | ⭐⭐⭐⭐⭐ | `--model qwen-vl` |

### Облачные API (требуют ключ)

- **Google Gemini** (`--model gemini`) — требует `GOOGLE_API_KEY`
- **Mistral Pixtral** (`--model mistral-pixtral`) — требует `MISTRAL_API_KEY`

## 🚀 Использование

### Справка по команде

```bash
./run.sh --help
```

### Основные параметры

```bash
./run.sh [ОПЦИИ]
```

| Опция | Описание | Пример |
|-------|---------|--------|
| `--source` | Путь к папке с файлами | `--source ./my_photos` |
| `--model` | Модель для описания | `--model florence-base` |
| `--device` | Устройство (cuda/cpu) | `--device cuda` |
| `--dry-run` | Проверка без изменений | `--dry-run` |
| `--max-workers` | Параллельные потоки | `--max-workers 4` |
| `--output-log` | Путь к логу | `--output-log results.json` |
| `--list-models` | Список моделей | `--list-models` |

## 📊 Логирование

По умолчанию логи сохраняются в `rename_log.json`:

```json
{
  "timestamp": "2025-11-27T12:34:56.789012",
  "old_name": "IMG_1234.jpg",
  "new_name": "cat_playing_with_yarn.jpg",
  "description": "cat playing with yarn",
  "file_type": "image",
  "success": true,
  "error": null
}
```

## ⚠️ Известные ограничения

1. **Qwen-VL** — требует специального способа загрузки (см. `QWEN_VL_STATUS.md`)
2. **LLaVA** — требует 23+ ГБ VRAM на GPU (CUDA OOM на меньших GPU)
3. **Первый запуск медленный** — модели загружаются с Hugging Face (~5-15 минут)
4. **Размер проекта** — после установки займет 15-30 ГБ (из-за моделей)

## 🔐 Безопасность

- ✓ **Сухой прогон** (`--dry-run`) позволяет проверить результаты перед изменениями
- ✓ **Логирование** всех операций для отката при необходимости
- ✓ **Резервное копирование** исходных имен файлов в логах
- ✓ **Изолированное окружение** — не влияет на систему

## 📝 Примеры

### Пример 1: Обработка папки с фотографиями

```bash
# Проверка перед изменениями
./run.sh --source ./vacation_photos --model florence-base --dry-run

# Если результаты хорошие, реальная обработка
./run.sh --source ./vacation_photos --model florence-base --max-workers 4
```

Результаты:
```
vacation_photos/
├── beach_sunset_with_couple.jpg
├── mountain_landscape_with_snow.jpg
├── family_picnic_by_lake.jpg
└── ...
```

### Пример 2: Быстрая обработка на слабом GPU

```bash
./run.sh --source ./large_collection --model florence-base --device cpu --max-workers 2
```

### Пример 3: Обработка с облачной моделью

```bash
export GOOGLE_API_KEY="your_key_here"
./run.sh --source ./photos --model gemini
```

## 🐛 Решение проблем

### "Python не найден"
**Решение:** Установите Python 3.8+ с https://www.python.org/

### "Permission denied: './setup.sh'"
**Решение:**
```bash
chmod +x setup.sh run.sh
```

### "CUDA out of memory"
**Решение:** Используйте CPU вместо GPU:
```bash
./run.sh --device cpu --source ./photos
```

### "Модель загружается очень долго"
**Решение:** Это нормально при первом использовании (5-15 минут). Далее модель будет кэширована.

## 📚 Документация

- **`PORTABLE_GUIDE.md`** — Подробное руководство по портативной установке
- **`VENV_SETUP.md`** — Информация о виртуальном окружении
- **`QWEN_VL_STATUS.md`** — Статус и альтернативы для Qwen-VL
- **`OPEN_MODELS.md`** — Информация об открытых моделях

## 🎓 Для разработчиков

### Разработка в изолированном окружении

```bash
# Активировать окружение вручную
source venv/bin/activate

# Установить новый пакет
pip install new_package

# Обновить requirements.txt
pip freeze > requirements.txt

# Деактивировать
deactivate
```

### Запуск тестов

```bash
source venv/bin/activate
python -m pytest test_renamer.py -v
```

## 📦 Распространение

### Компактная версия (только исходный код)

```bash
rm -rf venv
tar -czf renamer-source.tar.gz renamer/
# Размер: ~500 KB, пользователь запустит ./setup.sh
```

### Полная версия (с окружением)

```bash
tar -czf renamer-full.tar.gz renamer/
# Размер: ~15-30 GB, сразу готова к использованию
```

## 🤝 Участие в проекте

Если вы нашли баг или хотите добавить функцию:

1. Форкните проект
2. Создайте ветку (`git checkout -b feature/amazing-feature`)
3. Закоммитьте изменения (`git commit -m 'Add amazing feature'`)
4. Запушьте ветку (`git push origin feature/amazing-feature`)
5. Откройте Pull Request

## 📄 Лицензия

Проект распространяется под лицензией MIT. Подробно см. в файле `LICENSE`.

## 📧 Поддержка

Если у вас есть вопросы или проблемы:

1. Проверьте `PORTABLE_GUIDE.md` и `VENV_SETUP.md`
2. Посмотрите в логах `rename_log.json`
3. Откройте issue в репозитории

## 🎉 Благодарности

- **Florence-2** — Microsoft
- **Transformers** — Hugging Face
- **PyTorch** — Meta AI

---

**Версия:** 1.0  
**Дата:** 27 ноября 2025  
**Поддержка:** Linux, macOS, Windows (Python 3.8+)  
**Статус:** ✅ Готовый к использованию

## Примеры

### Обработка с логированием

```bash
python main.py -s ./media -l operations.json
```

### Сухой запуск (без изменений)

```bash
python main.py -s ./media --dry-run
```

### С использованием нескольких потоков

```bash
python main.py -s ./media -w 8
```

## Примечания

- Первый запуск потребует загрузку модели Florence (требуется интернет-соединение)
- Модель кэшируется локально после первой загрузки
- Процесс может быть ресурсоемким в зависимости от размера видеофайлов
