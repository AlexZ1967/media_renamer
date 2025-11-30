# 🚀 Быстрый старт с новыми моделями

## За 5 минут

### 1. Посмотреть все модели
```bash
python main.py --list-models
```

**Результат:** Вы увидите 10 доступных моделей:
- 8 локальных (работают без интернета)
- 2 облачных API

### 2. Попробовать на тестовых данных
```bash
# Сухой прогон (без переименования)
python main.py --source ./test_media --model florence-base --dry-run --max-filename-length 50 --name-language en
```

### 3. Выбрать нужную модель

#### Если нужна скорость (очень быстро)
```bash
python main.py --source ./media --model llava-1.5 --dry-run --max-filename-length 50 --name-language en
```

#### Если нужно хорошее качество
```bash
python main.py --source ./media --model qwen-vl --dry-run --max-filename-length 50 --name-language en
```

#### Если есть мощная GPU (лучшее качество)
```bash
python main.py --source ./media --model internvl --dry-run --max-workers 1 --max-filename-length 50 --name-language en
```

#### Если мало памяти (самая легкая модель)
```bash
python main.py --source ./media --model mobilevlm --dry-run --max-filename-length 50 --name-language en
```

#### Если нет GPU
```bash
python main.py --source ./media --model florence-base --device cpu --dry-run --max-filename-length 50 --name-language en
```

#### Если есть интернет (облачная, самая быстрая)
```bash
export GOOGLE_API_KEY='your-key'
python main.py --source ./media --model gemini --dry-run --max-filename-length 50 --name-language en
```

## Сравнение популярных моделей

### Для большинства людей
```bash
python main.py --source ./media --model llava-next --max-workers 4
```
**Лучший баланс скорость/качество**

### Для максимального качества
```bash
python main.py --source ./media --model internvl --max-workers 1
```
**Требует 24GB+ GPU памяти, очень точные описания**

### Для максимальной скорости (облачная)
```bash
export GOOGLE_API_KEY='your-key'
python main.py --source ./media --model gemini --max-workers 10
```
**Очень быстрая, не требует GPU, платная**

## Реальная обработка (с переименованием)

После того как вы проверили описания в сухом прогоне:

```bash
# Обработать файлы с выбранной моделью
python main.py --source ./media --model llava-next --max-workers 4

# Или с сохранением логов в другом файле
python main.py --source ./media --model qwen-vl --output-log results.json
```

## Если возникли проблемы

### "CUDA out of memory"
Уменьшить количество потоков или выбрать легче модель:
```bash
# Вариант 1: Меньше потоков
python main.py --source ./media --model qwen-vl --max-workers 1

# Вариант 2: Легче модель
python main.py --source ./media --model mobilevlm --max-workers 4

# Вариант 3: CPU
python main.py --source ./media --model florence-base --device cpu
```

### "Модель не загружается"
```bash
# Очистить кэш и переустановить
rm -rf ~/.cache/huggingface/
pip install --upgrade transformers torch
```

### "Медленная обработка"
```bash
# Увеличить потоки
python main.py --source ./media --model llava-1.5 --max-workers 8

# Или выбрать облачную модель (если есть интернет и API ключ)
export GOOGLE_API_KEY='your-key'
python main.py --source ./media --model gemini --max-workers 10
```

## Параметры командной строки

```bash
# Посмотреть помощь
python main.py --help

# Основные параметры
--source, -s              Путь к папке с медиа
--model, -m               Выбор модели (по умолчанию: florence-base)
--max-workers, -w         Количество потоков (по умолчанию: 2)
--device                  cuda или cpu (по умолчанию: cuda)
   --dry-run                 Проверка без переименования
   --max-filename-length     Лимит длины имени файла (по умолчанию 80)
   --filename-length-buffer  Запас символов сверх лимита (по умолчанию 15)
   --name-language           Язык для имен: en | ru | ru-translit (для Florence всегда en)
--output-log, -l          Файл для логов (по умолчанию: rename_log.json)
--list-models             Показать все модели
```

## Примеры команд

```bash
# Просто и быстро (Florence базовая, 2 потока)
python main.py --source ./media

# С LLaVA Next и 4 потоками
python main.py --source ./media --model llava-next --max-workers 4

# Тестовый запуск (без переименования)
python main.py --source ./media --model qwen-vl --dry-run

# Все опции вместе
python main.py \
  --source ./media \
  --model llava-next \
  --max-workers 4 \
  --device cuda \
  --output-log results.json

# На CPU (для слабых компьютеров)
python main.py --source ./media --model mobilevlm --device cpu --max-workers 8
```

## Где получить API ключи (для облачных моделей)

### Google Gemini
1. Перейти на https://makersuite.google.com/app/apikeys
2. Нажать "Create API Key"
3. Скопировать ключ
4. Использовать:
```bash
export GOOGLE_API_KEY='paste-your-key-here'
python main.py --source ./media --model gemini
```

### Mistral Pixtral
1. Перейти на https://console.mistral.ai/
2. Создать API ключ
3. Скопировать ключ
4. Использовать:
```bash
export MISTRAL_API_KEY='paste-your-key-here'
python main.py --source ./media --model mistral-pixtral
```

## Что дальше?

- Прочитайте [OPEN_MODELS.md](OPEN_MODELS.md) для подробного описания каждой модели
- Посмотрите [README.md](README.md) для полной документации
- Изучите примеры в [EXAMPLES.py](EXAMPLES.py)

---

**💡 Совет:** Для большинства задач используйте `llava-next` - отличное качество и скорость!
