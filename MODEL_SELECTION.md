# 🎯 Выбор Модели для Описания Изображений

## Обзор

Программа Media File Renamer поддерживает несколько различных моделей искусственного интеллекта для описания изображений. Вы можете выбрать наиболее подходящую модель в зависимости от ваших требований к скорости, точности и наличию интернета.

## 📋 Доступные модели

### ЛОКАЛЬНЫЕ МОДЕЛИ (работают без интернета)

#### 1. **Florence-2-Base** (рекомендуется)
```
ID: florence-base
Полный ID: microsoft/Florence-2-base
Размер: ~1.5 GB
Производительность: ⚡ Быстрая (0.15 сек/файл)
Точность: ✅ Хорошая
```

**Преимущества:**
- Быстрая обработка
- Требует меньше памяти
- Оптимальна для большинства задач
- Работает без интернета
- Хороший баланс между скоростью и точностью

**Недостатки:**
- Меньшая точность по сравнению с Large версией

**Рекомендуется для:**
- Массовой обработки большого количества файлов
- Когда скорость критична
- Ограниченные ресурсы GPU/CPU
- Работа без интернета

---

#### 2. **Florence-2-Large**
```
ID: florence-large
Полный ID: microsoft/Florence-2-large
Размер: ~5 GB
Производительность: 🐢 Медленная (0.35 сек/файл)
Точность: ⭐⭐⭐ Отличная
```

**Преимущества:**
- Максимальная точность описаний
- Лучше распознает детали и контекст
- Более подробные описания
- Работает без интернета

**Недостатки:**
- Медленнее в обработке
- Требует больше памяти GPU
- Дольше загружается

**Рекомендуется для:**
- Когда качество важнее скорости
- Критичные изображения, требующие точного описания
- Если у вас есть мощный GPU (8GB+ VRAM)

---

#### 3. **BLIP-2** (экспериментально)
```
ID: blip2
Полный ID: Salesforce/blip2-opt-6.7b
Размер: ~12 GB
Производительность: 🐢 Очень медленная (0.50 сек/файл)
Точность: ⭐⭐⭐ Хорошая
```

**Преимущества:**
- Альтернативная архитектура
- Хорошая точность описаний
- Другой стиль описаний (может быть полезно)
- Работает без интернета

**Недостатки:**
- Требует очень много памяти
- Самая медленная
- Более сложная установка

**Рекомендуется для:**
- Экспериментов с разными моделями
- Специальных случаев, когда Florence не подходит

---

### ОБЛАЧНЫЕ API МОДЕЛИ (требуют интернет и API ключ)

#### 4. **Google Gemini 2.0 Flash** ⚡
```
ID: gemini
Полный ID: gemini-2.0-flash
Размер: облачная (0 GB локально)
Производительность: ⚡⚡⚡ Очень быстрая (~0.5 сек/файл + интернет)
Точность: ⭐⭐⭐⭐ Очень хорошая
```

**Преимущества:**
- Очень быстрая обработка
- Не требует GPU/большой памяти
- Отличная точность описаний
- Облачная обработка (масштабируемо)
- Бесплатный tier с ограничением

**Недостатки:**
- Требует интернет соединение
- Требует API ключ Google
- Потенциальная задержка сети
- Данные отправляются в облако

**Требует:**
- API ключ от [Google AI Studio](https://aistudio.google.com/app/apikey)
- Установка: `pip install google-generativeai`

**Рекомендуется для:**
- Когда нет GPU
- Обработка на слабых машинах
- Высокие требования к скорости
- Разовые обработки (есть бесплатный лимит)

---

#### 5. **Mistral Pixtral 12B**
```
ID: mistral-pixtral
Полный ID: pixtral-12b-2409
Размер: облачная (0 GB локально)
Производительность: ⚡ Быстрая (~1 сек/файл + интернет)
Точность: ⭐⭐⭐⭐ Отличная
```

**Преимущества:**
- Хорошая скорость обработки
- Не требует GPU/большой памяти
- Очень хорошая точность
- Специализирована на описании изображений
- Облачная обработка

**Недостатки:**
- Требует интернет соединение
- Требует API ключ Mistral
- Платная модель (нет бесплатного тира)
- Потенциальная задержка сети

**Требует:**
- API ключ от [Mistral AI Console](https://console.mistral.ai/api-keys/)
- Установка: `pip install mistralai`

**Рекомендуется для:**
- Когда нет GPU
- Требуется максимальная точность описаний
- Специализированные задачи
- Использование Mistral в других местах

---

## 🚀 Способы использования

### Просмотр доступных моделей
```bash
python main.py --list-models
```

Выведет полный список всех доступных моделей с описаниями.

### Использование модели по умолчанию (florence-base)
```bash
python main.py --source ./media --dry-run
```

### Использование локальной модели
```bash
# Базовая Florence
python main.py --source ./media --model florence-base --dry-run

# Большая Florence (более точная)
python main.py --source ./media --model florence-large --dry-run

# BLIP-2
python main.py --source ./media --model blip2 --dry-run
```

### Использование Google Gemini API
```bash
# 1. Получить API ключ на https://aistudio.google.com/app/apikey
# 2. Установить зависимость
pip install google-generativeai

# 3. Установить переменную окружения
export GOOGLE_API_KEY='your-api-key'

# 4. Запустить с моделью Gemini
python main.py --source ./media --model gemini --dry-run
```

### Использование Mistral Pixtral API
```bash
# 1. Получить API ключ на https://console.mistral.ai/api-keys/
# 2. Установить зависимость
pip install mistralai

# 3. Установить переменную окружения
export MISTRAL_API_KEY='your-api-key'

# 4. Запустить с моделью Mistral
python main.py --source ./media --model mistral-pixtral --dry-run
```

### Полный пример с опциями
```bash
python main.py \
    --source ./my_images \
    --model florence-large \
    --max-workers 4 \
    --device cuda \
    --dry-run
```

## 🎨 Примеры описаний

Одно и то же изображение может быть описано по-разному в зависимости от модели:

### Florence-2-Base
```
"A painting of a church in the snow"
```

### Florence-2-Large
```
"A detailed watercolor painting of a white church with golden domes in a snowy landscape"
```

### Gemini 2.0
```
"A beautiful rendering of an Orthodox church with golden domes covered in fresh snow"
```

### Mistral Pixtral
```
"An ornate white church with golden onion domes nestled in a snow-covered landscape"
```

## 💾 Требования к ресурсам

| Модель | GPU | CPU | Интернет | API ключ |
|--------|-----|-----|----------|---------|
| Florence-Base | 2GB | 8GB | ❌ | ❌ |
| Florence-Large | 6GB | 16GB | ❌ | ❌ |
| BLIP-2 | 12GB | 32GB | ❌ | ❌ |
| Gemini | 0GB | 1GB | ✅ | ✅ |
| Mistral Pixtral | 0GB | 1GB | ✅ | ✅ |

## ⚙️ Рекомендации по выбору

### Для начинающих пользователей
Используйте **florence-base** - это отличный выбор для большинства случаев:
```bash
python main.py --source ./media --dry-run
```

### Для использования на слабом ПК
Используйте **Gemini** (облачная обработка, не требует GPU):
```bash
export GOOGLE_API_KEY='your-api-key'
python main.py --source ./media --model gemini --dry-run
```

### Для улучшения качества описаний
Попробуйте **florence-large** (если есть мощный GPU):
```bash
python main.py --source ./media --model florence-large --dry-run
```

### Для максимальной точности в облаке
Используйте **mistral-pixtral** (требует платный API):
```bash
export MISTRAL_API_KEY='your-api-key'
python main.py --source ./media --model mistral-pixtral --dry-run
```

### Для экспериментов
Сравните результаты разных моделей на небольшом наборе файлов:
```bash
# Тест с базовой моделью
python main.py --source ./test_media --model florence-base --dry-run

# Тест с большой моделью
python main.py --source ./test_media --model florence-large --dry-run

# Тест с Gemini
export GOOGLE_API_KEY='your-api-key'
python main.py --source ./test_media --model gemini --dry-run

# Сравните логи в rename_log.json
cat rename_log.json | grep description
```

## 🔄 Переключение моделей

Вы можете переключаться между моделями в любой момент:

1. Локальные модели загружаются из диска (~/.cache/huggingface/)
2. Каждая модель загружается отдельно
3. При переключении на новую модель старая выгружается

## 📊 Сравнение производительности

На машине с GPU NVIDIA RTX 3060 (12GB VRAM):

| Метрика | Florence-Base | Florence-Large | Gemini | Mistral |
|---------|---------------|----------------|--------|---------|
| Время загрузки | 2-3 сек | 4-5 сек | <1 сек | <1 сек |
| Время на файл | 0.15 сек | 0.35 сек | 0.5 сек | 1.0 сек |
| 100 файлов | ~15 сек | ~35 сек | ~50 сек | ~100 сек |
| Потребление GPU | 2GB | 6GB | 0GB | 0GB |

## 🐛 Решение проблем

### Ошибка: "Model not found"
Убедитесь, что модель указана правильно:
```bash
python main.py --list-models  # Показать доступные модели
```

### Ошибка: "CUDA out of memory"
Используйте более легкую модель или облачную:
```bash
# Вариант 1: Florence Base вместо Large
python main.py --source ./media --model florence-base

# Вариант 2: Облачная модель (Gemini)
export GOOGLE_API_KEY='your-api-key'
python main.py --source ./media --model gemini
```

### Ошибка: "API key not found"
Убедитесь, что установлена переменная окружения:
```bash
# Для Google Gemini
export GOOGLE_API_KEY='your-api-key'

# Для Mistral
export MISTRAL_API_KEY='your-api-key'

# Проверить
echo $GOOGLE_API_KEY  # или MISTRAL_API_KEY
```

### Медленная обработка локальной моделью
Попробуйте облачную модель:
```bash
python main.py --source ./media --model gemini --max-workers 4
```

### Высокая стоимость API запросов
- Google Gemini имеет бесплатный tier
- Mistral платный, но доступен (~$0.00005 за картинку)
- Для больших объемов используйте локальные модели

## 📖 Дополнительная информация

- [Microsoft Florence-2 GitHub](https://github.com/microsoft/Florence)
- [Salesforce BLIP-2 GitHub](https://github.com/salesforce/LAVIS)
- [Google Gemini API](https://ai.google.dev/)
- [Mistral AI](https://www.mistral.ai/)
- [Hugging Face Model Hub](https://huggingface.co/models)


## 📋 Доступные модели

### 1. **Florence-2-Base** (рекомендуется)
```
ID: florence-base
Полный ID: microsoft/Florence-2-base
Размер: ~1.5 GB
Производительность: ⚡ Быстрая
Точность: ✅ Хорошая
```

**Преимущества:**
- Быстрая обработка
- Требует меньше памяти
- Оптимальна для большинства задач
- Хороший баланс между скоростью и точностью

**Недостатки:**
- Меньшая точность по сравнению с Large версией

**Рекомендуется для:**
- Массовой обработки большого количества файлов
- Когда скорость критична
- Ограниченные ресурсы GPU/CPU

---

### 2. **Florence-2-Large**
```
ID: florence-large
Полный ID: microsoft/Florence-2-large
Размер: ~5 GB
Производительность: 🐢 Медленная
Точность: ⭐⭐⭐ Отличная
```

**Преимущества:**
- Максимальная точность описаний
- Лучше распознает детали и контекст
- Более подробные описания

**Недостатки:**
- Медленнее в обработке
- Требует больше памяти GPU
- Дольше загружается

**Рекомендуется для:**
- Когда качество важнее скорости
- Критичные изображения, требующие точного описания
- Если у вас есть мощный GPU (8GB+ VRAM)

---

### 3. **BLIP-2** (экспериментально)
```
ID: blip2
Полный ID: Salesforce/blip2-opt-6.7b
Размер: ~12 GB
Производительность: 🐢 Очень медленная
Точность: ⭐⭐⭐ Хорошая
```

**Преимущества:**
- Альтернативная архитектура
- Хорошая точность описаний
- Другой стиль описаний (может быть полезно)

**Недостатки:**
- Требует очень много памяти
- Самая медленная
- Более сложная установка

**Рекомендуется для:**
- Экспериментов с разными моделями
- Специальных случаев, когда Florence не подходит

---

## 🚀 Способы использования

### Просмотр доступных моделей
```bash
python main.py --list-models
```

Выведет полный список всех доступных моделей с описаниями.

### Использование модели по умолчанию (florence-base)
```bash
python main.py --source ./media --dry-run
```

### Выбор конкретной модели
```bash
# Использовать Florence Large
python main.py --source ./media --model florence-large --dry-run

# Использовать BLIP-2
python main.py --source ./media --model blip2 --dry-run
```

### Полный пример с опциями
```bash
python main.py \
    --source ./my_images \
    --model florence-large \
    --max-workers 4 \
    --device cuda \
    --dry-run
```

## 🎨 Примеры описаний

Одно и то же изображение может быть описано по-разному в зависимости от модели:

### Florence-2-Base
```
"A painting of a church in the snow"
```

### Florence-2-Large
```
"A detailed watercolor painting of a white church with golden domes in a snowy landscape"
```

### BLIP-2
```
"church building covered with snow"
```

## 💾 Требования к памяти

| Модель | GPU | CPU |
|--------|-----|-----|
| Florence-Base | 2GB | 8GB |
| Florence-Large | 6GB | 16GB |
| BLIP-2 | 12GB | 32GB |

## ⚙️ Рекомендации

### Для начинающих пользователей
Используйте **florence-base** - это отличный выбор для большинства случаев:
```bash
python main.py --source ./media --dry-run
```

### Для улучшения качества описаний
Если качество описаний не устраивает, попробуйте **florence-large**:
```bash
python main.py --source ./media --model florence-large --dry-run
```

### Для экспериментов
Сравните результаты разных моделей на небольшом наборе файлов:
```bash
# Тест с базовой моделью
python main.py --source ./test_media --model florence-base --dry-run

# Тест с большой моделью
python main.py --source ./test_media --model florence-large --dry-run

# Сравните логи в rename_log.json
cat rename_log.json | grep description
```

## 🔄 Переключение моделей

Вы можете переключаться между моделями в любой момент. Каждая модель загружается отдельно, поэтому:

1. Первый запуск с новой моделью займет время на загрузку
2. Модель будет закеширована на диске (~/.cache/huggingface/)
3. Следующие запуски с этой моделью будут быстрее

## 📊 Сравнение производительности

На машине с GPU NVIDIA RTX 3060 (12GB VRAM):

| Метрика | Florence-Base | Florence-Large | BLIP-2 |
|---------|---------------|----------------|--------|
| Время загрузки | 2-3 сек | 4-5 сек | 6-8 сек |
| Время на файл | 0.15 сек | 0.35 сек | 0.50 сек |
| 100 файлов | ~15 сек | ~35 сек | ~50 сек |
| Потребление GPU | 2GB | 6GB | 10GB |

## 🐛 Решение проблем

### Ошибка: "Model not found"
Убедитесь, что модель указана правильно:
```bash
python main.py --list-models  # Показать доступные модели
```

### Ошибка: "CUDA out of memory"
Используйте более легкую модель или CPU:
```bash
python main.py --source ./media --model florence-base --device cpu
```

### Медленная обработка
Попробуйте Florence-Base вместо Large:
```bash
python main.py --source ./media --model florence-base --max-workers 4
```

## 📖 Дополнительная информация

- [Microsoft Florence-2 GitHub](https://github.com/microsoft/Florence)
- [Salesforce BLIP-2 GitHub](https://github.com/salesforce/LAVIS)
- [Hugging Face Model Hub](https://huggingface.co/models)
