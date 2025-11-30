# 📊 Проект Media File Renamer - Полная сводка

## 🎯 Назначение проекта

Автоматическое описание и переименование медиа файлов (изображения и видео) с использованием различных моделей AI:
- **Локальные модели** (без интернета, без API ключей) - 8 моделей
- **Облачные API модели** (требуют интернет и API ключ) - 2 модели

**Всего доступно 10 разных моделей AI для описания изображений.**

---

## 📦 Структура проекта

```
.
├── 📄 Основные модули Python
│   ├── main.py                     # CLI точка входа, оркестрация обработки
│   ├── config.py                   # Конфиг, определение 10 моделей
│   ├── florence_model.py           # Работа с Florence-2 моделями
│   ├── open_models.py              # Работа с LLaVA, Qwen, InternVL, MobileVLM
│   ├── api_models.py               # Google Gemini и Mistral Pixtral API
│   ├── media_processor.py          # Загрузка изображений и кадров видео
│   ├── renamer.py                  # Логика переименования файлов
│   └── logger.py                   # JSON логирование операций
│
├── 📚 Документация
│   ├── README.md                   # Основной README (обновлен)
│   ├── QUICK_START.md              # Быстрый старт (старый)
│   ├── QUICK_START_NEW_MODELS.md   # Быстрый старт с новыми моделями ⭐ НОВЫЙ
│   ├── MODEL_SELECTION.md          # Рекомендации по выбору моделей
│   ├── OPEN_MODELS.md              # Подробное описание всех моделей ⭐ НОВЫЙ
│   ├── MODELS_UPDATE.md            # Отчет о добавленных моделях ⭐ НОВЫЙ
│   ├── SETUP.md                    # Установка и конфигурация
│   ├── TROUBLESHOOTING.md          # Решение проблем
│   └── PROJECT_INFO.md             # Информация о проекте
│
├── 💻 Примеры и тесты
│   ├── EXAMPLES.py                 # Примеры использования
│   ├── USAGE.py                    # Примеры использования (альтернатива)
│   └── test_renamer.py             # Unit тесты (12 тестов)
│
├── ⚙️ Конфигурация
│   ├── requirements.txt            # Python зависимости
│   ├── START.sh                    # Shell скрипт для запуска
│   ├── install.sh                  # Shell скрипт установки
│   └── .copilot-instructions.md    # Инструкции для Copilot
│
└── 🧪 Тестовые данные
    └── test_media/                 # Папка с тестовыми изображениями (42 файла, 37MB)
```

---

## 🤖 Доступные модели

### Локальные модели (8 штук)

| # | Модель | ID | Размер | Скорость | Качество | Параметры |
|---|--------|----|---------|---------|---------|-----------| 
| 1 | **florence-base** | microsoft/Florence-2-base | 1.5GB | ⚡⚡⚡⚡ | ✅ | 770M |
| 2 | **florence-large** | microsoft/Florence-2-large | 5GB | ⚡⚡ | ✅✅ | 2.5B |
| 3 | **llava-1.5** ⭐ | llava-hf/llava-1.5-7b-hf | 15GB | ⚡⚡⚡ | ✅✅ | 7B |
| 4 | **llava-next** ⭐ | llava-hf/llava-v1.6-mistral-7b | 15GB | ⚡⚡⚡ | ✅✅✅ | 7B |
| 5 | **qwen-vl** ⭐ | Qwen/Qwen-VL | 14GB | ⚡⚡⚡ | ✅✅✅ | 6.7B |
| 6 | **internvl** ⭐ | OpenGVLab/InternVL-Chat-V1-5 | 50GB | ⚡⚡ | ✅✅✅✅ | 26B |
| 7 | **mobilevlm** ⭐ | MTLab/MobileVLM-3B | 7GB | ⚡⚡⚡⚡ | ✅ | 3B |
| 8 | **blip2** | Salesforce/blip2-opt-6.7b | 12GB | ⚡ | ✅✅ | 6.7B |

⭐ = Новые модели (добавлены в текущей версии)

### Облачные API модели (2 штуки)

| # | Модель | Провайдер | Скорость | Качество | Требует API |
|---|--------|-----------|----------|----------|-------------|
| 1 | **gemini** | Google | ⚡⚡⚡⚡ | ✅✅✅✅ | Да |
| 2 | **mistral-pixtral** | Mistral | ⚡⚡⚡ | ✅✅✅✅ | Да |

---

## 🔧 Реализованные компоненты

### 1. **main.py** (15KB, 239 строк)
- ✅ CLI интерфейс с argparse
- ✅ Поддержка 10 моделей через `--model`
- ✅ Параллельная обработка ThreadPoolExecutor
- ✅ Потокобезопасность (threading.Lock)
- ✅ Режим сухого прогона (`--dry-run`)
- ✅ Логирование операций
- ✅ Команда `--list-models`

### 2. **config.py** (4.6KB)
- ✅ Определение всех 10 моделей с метаданными
- ✅ Поддерживаемые расширения файлов
- ✅ Параметры обработки
- ✅ API ключи из переменных окружения
- ✅ Пути и конфигурация

### 3. **florence_model.py** (11KB, 236 строк)
- ✅ Загрузка Florence моделей
- ✅ Описание изображений
- ✅ Потокобезопасность
- ✅ Очистка описаний от артефактов
- ✅ GPU/CPU поддержка

### 4. **open_models.py** (14KB, 330 строк) ⭐ НОВЫЙ
- ✅ Базовый класс OpenVisionModel
- ✅ LLaVAModel для llava-1.5 и llava-next
- ✅ QwenVLModel для Qwen-VL
- ✅ InternVLModel для InternVL
- ✅ MobileVLMModel для MobileVLM
- ✅ Унифицированный интерфейс
- ✅ Потокобезопасность
- ✅ Выгрузка из памяти

### 5. **api_models.py** (9.3KB, 250 строк)
- ✅ GeminiAPIModel для Google Gemini
- ✅ MistralPixtralAPIModel для Mistral
- ✅ Base64 кодирование изображений
- ✅ Обработка API ошибок
- ✅ Очистка описаний

### 6. **media_processor.py** (5.3KB, 145 строк)
- ✅ Загрузка изображений (JPG, PNG, GIF и т.д.)
- ✅ Извлечение кадров из видео
- ✅ Определение лучшего кадра видео
- ✅ Обработка ошибок загрузки

### 7. **renamer.py** (5.4KB, 149 строк)
- ✅ Создание безопасных имен файлов
- ✅ Санитизация специальных символов
- ✅ Проверка валидности переименования
- ✅ Разрешение конфликтов имен
- ✅ 12 unit тестов ✅

### 8. **logger.py** (2.9KB, 66 строк)
- ✅ JSON логирование
- ✅ Запись всех операций
- ✅ Подсчет статистики
- ✅ Обработка ошибок

---

## 📖 Документация

### Для новичков
- **[QUICK_START_NEW_MODELS.md](QUICK_START_NEW_MODELS.md)** ⭐ Начните отсюда!
  - Быстрый старт за 5 минут
  - Примеры команд
  - Советы по выбору моделей

### Для подробного изучения
- **[OPEN_MODELS.md](OPEN_MODELS.md)** - Детальное описание всех 10 моделей
- **[MODEL_SELECTION.md](MODEL_SELECTION.md)** - Рекомендации по выбору
- **[README.md](README.md)** - Основная документация

### Для решения проблем
- **[TROUBLESHOOTING.md](TROUBLESHOOTING.md)** - FAQ и решения
- **[SETUP.md](SETUP.md)** - Установка

### Другое
- **[MODELS_UPDATE.md](MODELS_UPDATE.md)** - Отчет о новых моделях
- **[PROJECT_INFO.md](PROJECT_INFO.md)** - Информация о проекте

---

## 🚀 Быстрый старт

### 1. Установка
```bash
pip install -r requirements.txt
```

### 2. Посмотреть модели
```bash
python main.py --list-models
```

### 3. Тестовый запуск
```bash
python main.py --source ./test_media --model florence-base --dry-run
```

### 4. Реальная обработка
```bash
python main.py --source ./media --model llava-next --max-workers 4
```

---

## 💡 Рекомендации

### Для новичков
- Используйте `florence-base` - простая и быстрая
- Сначала запустите с `--dry-run` для проверки

### Для большинства (РЕКОМЕНДУЕТСЯ)
- Используйте `llava-next` - отличное качество и скорость
```bash
python main.py --source ./media --model llava-next --max-workers 4
```

### Для максимального качества
- Используйте `internvl` (требует 24GB+ GPU)
```bash
python main.py --source ./media --model internvl --max-workers 1
```

### Для максимальной скорости
- Используйте Google Gemini API (требует интернет и API ключ)
```bash
export GOOGLE_API_KEY='your-key'
python main.py --source ./media --model gemini --max-workers 10
```

### Если мало памяти
- Используйте `mobilevlm` - самая легкая (3B параметров, 7GB)
```bash
python main.py --source ./media --model mobilevlm --device cpu --max-workers 8
```

---

## 📊 Статистика проекта

### Код
- **8 модулей Python** (~1000 строк кода)
- **4 класса для моделей AI** (Florence, LLaVA, Qwen, InternVL, MobileVLM, Gemini, Mistral)
- **Поддержка потокобезопасности** (threading.Lock)
- **12 unit тестов** ✅

### Документация
- **7 файлов документации** (~3000 строк)
- **Подробное описание 10 моделей**
- **Рекомендации и советы**
- **FAQ и решение проблем**

### Модели AI
- **10 моделей всего**
- **8 локальных** (работают без интернета)
- **2 облачных** (требуют API ключ)
- **Параметры от 3B до 26B**
- **Размер от 1.5GB до 50GB**

---

## ✨ Основные особенности

✅ **Множественные модели** - Выбирайте из 10 разных моделей AI  
✅ **Потокобезопасность** - Параллельная обработка через ThreadPoolExecutor  
✅ **Локальная обработка** - 8 моделей работают без интернета  
✅ **API поддержка** - Google Gemini и Mistral Pixtral  
✅ **GPU/CPU** - Поддержка как GPU так и CPU  
✅ **Сухой прогон** - Проверка без переименования файлов  
✅ **JSON логирование** - Все операции записываются в JSON  
✅ **Легко использовать** - Простой CLI интерфейс  
✅ **Хорошо документировано** - Полная документация  
✅ **Протестировано** - Unit тесты включены  

---

## 🔄 Архитектура обработки

```
Пользователь
    ↓
main.py (CLI)
    ↓
Выбор модели
    ├─→ Florence (florence-base или large)
    ├─→ LLaVA (llava-1.5 или llava-next)
    ├─→ Qwen VL (qwen-vl)
    ├─→ InternVL (internvl)
    ├─→ MobileVLM (mobilevlm)
    ├─→ BLIP-2 (blip2)
    ├─→ Google Gemini (gemini) - API
    └─→ Mistral Pixtral (mistral-pixtral) - API
    ↓
MediaFileRenamer
    ├─→ ThreadPoolExecutor (многопоточность)
    ├─→ Lock (потокобезопасность)
    ├─→ MediaProcessor (загрузка файлов)
    ├─→ Выбранная модель (описание)
    ├─→ FileRenamer (переименование)
    └─→ OperationLogger (логирование)
    ↓
JSON логи
Переименованные файлы
```

---

## 📦 Требования

- **Python 3.8+** (3.10+ рекомендуется)
- **torch 2.0+**
- **transformers 4.30+**
- **opencv-python** для видео
- **pillow** для изображений
- **CUDA 12.1+** для GPU (опционально)

---

## 🎓 Примеры использования

```bash
# Список всех моделей
python main.py --list-models

# Быстрый тест (Florence базовая)
python main.py --source ./test_media --dry-run

# С LLaVA Next
python main.py --source ./media --model llava-next --dry-run

# Реальная обработка с 4 потоками
python main.py --source ./media --model qwen-vl --max-workers 4

# С облачной моделью (Gemini)
export GOOGLE_API_KEY='your-key'
python main.py --source ./media --model gemini

# На CPU (для слабых компьютеров)
python main.py --source ./media --model mobilevlm --device cpu
```

---

## 🐛 Решение проблем

Смотрите [TROUBLESHOOTING.md](TROUBLESHOOTING.md) для:
- CUDA out of memory ошибок
- Проблем с загрузкой моделей
- Медленной обработки
- Других технических вопросов

---

## 📝 Лицензия

MIT

---

## 🙏 Благодарности

Спасибо разработчикам:
- **Microsoft** - Florence-2
- **LLaVA Team** - LLaVA
- **Alibaba** - Qwen-VL
- **OpenGVLab** - InternVL
- **Meituan/MTLab** - MobileVLM
- **Salesforce** - BLIP-2
- **Google** - Gemini API
- **Mistral AI** - Pixtral API

---

**Версия:** 2.0  
**Дата:** 2025-01-20  
**Статус:** ✅ Полностью готово к использованию  
**Модели:** 10 (8 локальных + 2 API)
