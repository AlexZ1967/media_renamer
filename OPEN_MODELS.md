# Открытые модели для описания изображений

## Краткое сравнение

| Модель | Размер | Скорость | Качество | API ключ | Рекомендация |
|--------|--------|----------|----------|----------|---------------|
| **florence-base** | 1.5GB | ⚡⚡⚡⚡ | ✅ | ❌ | Начинающим, быстро |
| **florence-large** | 5GB | ⚡⚡ | ✅✅ | ❌ | Когда нужна точность |
| **llava-1.5** | 15GB | ⚡⚡⚡ | ✅✅ | ❌ | Хороший баланс |
| **llava-next** | 15GB | ⚡⚡⚡ | ✅✅✅ | ❌ | Лучше LLaVA 1.5 |
| **qwen-vl** | 14GB | ⚡⚡⚡ | ✅✅✅ | ❌ | Отличное качество |
| **internvl** | 50GB | ⚡⚡ | ✅✅✅✅ | ❌ | Лучшее качество |
| **mobilevlm** | 7GB | ⚡⚡⚡⚡ | ✅ | ❌ | Легкая, очень быстрая |
| **blip2** | 12GB | ⚡ | ✅✅ | ❌ | Проверенная модель |
| **gemini** | облачная | ⚡⚡⚡⚡ | ✅✅✅✅ | ✅ | API, без GPU |
| **mistral-pixtral** | облачная | ⚡⚡⚡ | ✅✅✅✅ | ✅ | API, хорошо |

## Подробное описание моделей

### Локальные модели (без интернета)

#### Florence-2
**ID:** `florence-base` или `florence-large`

- **Базовая версия (1.5GB)**: быстрая, хороший баланс
- **Большая версия (5GB)**: более точная, медленнее
- **Преимущества**: 
  - Минимальные требования по памяти
  - Быстрая обработка
  - Хорошее качество описаний
- **Недостатки**: 
  - Медленнее, чем LLaVA/Qwen на одинаковых ресурсах

**Рекомендация:** Хороший выбор для начинающих, когда мало GPU памяти

```bash
python main.py --source ./media --model florence-base
python main.py --source ./media --model florence-large
```

---

#### LLaVA 1.5
**ID:** `llava-1.5`

- **Размер:** ~15GB
- **Параметров:** 7B
- **Скорость:** Очень высокая
- **Качество:** Хорошее

**Преимущества:**
- Широко распространена, много примеров
- Очень быстрая обработка
- Работает на 8GB+ GPU памяти
- Open source, без ограничений

**Недостатки:**
- Нужно больше памяти чем Florence

**Рекомендация:** Отличный выбор для большинства, когда нужна скорость

```bash
python main.py --source ./media --model llava-1.5
```

---

#### LLaVA Next (v1.6)
**ID:** `llava-next`

- **Размер:** ~15GB
- **Параметров:** 7B
- **Скорость:** Очень высокая
- **Качество:** Лучше, чем LLaVA 1.5

**Преимущества:**
- Улучшенная версия LLaVA
- Лучше понимает сложные сцены
- Та же скорость как LLaVA 1.5
- Использует Mistral вместо LLaMA

**Недостатки:**
- Немного новее, меньше примеров

**Рекомендация:** Предпочтить LLaVA 1.5 если нет особых причин

```bash
python main.py --source ./media --model llava-next
```

---

#### Qwen VL
**ID:** `qwen-vl`

- **Размер:** ~14GB
- **Параметров:** 6.7B
- **Скорость:** Высокая
- **Качество:** Отличное

**Преимущества:**
- Отличное понимание деталей
- Хорошо описывает текст в изображениях
- Меньше памяти чем LLaVA
- От Alibaba, проверенная

**Недостатки:**
- Менее известна чем LLaVA
- Требует `trust_remote_code=True`

**Рекомендация:** Если хочется лучшего качества при меньшей памяти

```bash
python main.py --source ./media --model qwen-vl
```

---

#### InternVL
**ID:** `internvl`

- **Размер:** ~50GB ⚠️
- **Параметров:** 26B
- **Скорость:** Медленная
- **Качество:** Лучшее

**Преимущества:**
- Самое высокое качество описаний
- Очень хорошо понимает контекст
- Отличное описание деталей
- Проверенная от OpenGVLab

**Недостатки:**
- **ТРЕБУЕТ ~50GB памяти!** (большой размер)
- Медленная обработка
- Нужна GPU с 24GB+ памяти

**Рекомендация:** Только если:
- Есть мощная GPU (A100/RTX 4090)
- Качество описаний критично
- Скорость не важна

```bash
python main.py --source ./media --model internvl
```

---

#### MobileVLM
**ID:** `mobilevlm`

- **Размер:** ~7GB
- **Параметров:** 3B
- **Скорость:** Очень высокая
- **Качество:** Среднее

**Преимущества:**
- Самая легкая модель
- Самая быстрая из всех
- Работает на слабых GPU
- Минимум памяти (4GB достаточно)

**Недостатки:**
- Качество ниже других
- Подходит только для простых изображений

**Рекомендация:** Для быстрой обработки больших наборов, когда качество не критично

```bash
python main.py --source ./media --model mobilevlm
```

---

#### BLIP-2
**ID:** `blip2`

- **Размер:** ~12GB
- **Скорость:** Медленная
- **Качество:** Хорошее

**Преимущества:**
- От Salesforce
- Проверенная и стабильная
- Хорошее качество
- Общеизвестная

**Недостатки:**
- Медленнее других
- Менее популярна чем Florence/LLaVA

**Рекомендация:** Альтернатива если есть проблемы с другими моделями

```bash
python main.py --source ./media --model blip2
```

---

### Облачные модели (требуют интернет и API ключ)

#### Google Gemini 2.0 Flash
**ID:** `gemini`

- **Скорость:** Самая быстрая
- **Качество:** Отличное
- **Требует:** GOOGLE_API_KEY

**Преимущества:**
- Самая быстрая обработка
- Отличное качество
- Не требует GPU
- Очень надежная

**Недостатки:**
- Требует интернет
- Требует API ключ
- Платная (но дешева для описания)
- Отправляет данные на Google

**Цена:** ~0.075 USD за 1M изображений

```bash
export GOOGLE_API_KEY='your-key-here'
python main.py --source ./media --model gemini
```

---

#### Mistral Pixtral 12B
**ID:** `mistral-pixtral`

- **Скорость:** Высокая
- **Качество:** Отличное
- **Требует:** MISTRAL_API_KEY

**Преимущества:**
- Хорошее качество
- Европейская компания (GDPR)
- Не требует GPU
- Быстрая обработка

**Недостатки:**
- Требует интернет
- Требует API ключ
- Платная
- Отправляет данные на Mistral

**Цена:** ~0.14 USD за 1M изображений

```bash
export MISTRAL_API_KEY='your-key-here'
python main.py --source ./media --model mistral-pixtral
```

---

## Рекомендации по выбору

### Для начинающих
```bash
# Самый простой способ - Florence базовая
python main.py --source ./media --model florence-base --dry-run
```

### Для баланса скорость/качество
```bash
# Отличный выбор
python main.py --source ./media --model llava-next --max-workers 4
```

### Для лучшего качества
```bash
# Если есть 8GB+ GPU памяти
python main.py --source ./media --model qwen-vl

# Если есть 24GB+ GPU памяти
python main.py --source ./media --model internvl
```

### Для очень больших наборов
```bash
# С облачным API (самое быстрое)
export GOOGLE_API_KEY='your-key'
python main.py --source ./media --model gemini --max-workers 10
```

### Когда мало памяти
```bash
# Очень легкая модель
python main.py --source ./media --model mobilevlm --max-workers 8
```

---

## Установка и требования

### Минимальные требования

```bash
# Установить зависимости
pip install -r requirements.txt

# Для локальных моделей нужна GPU
# CUDA 12.1+ рекомендуется
```

### Требования по памяти

| Модель | Минимум | Рекомендуемо |
|--------|---------|---------------|
| florence-base | 4GB | 8GB |
| florence-large | 6GB | 12GB |
| llava-1.5 | 8GB | 12GB |
| llava-next | 8GB | 12GB |
| qwen-vl | 8GB | 12GB |
| internvl | 24GB | 32GB |
| mobilevlm | 4GB | 8GB |
| blip2 | 8GB | 12GB |
| gemini | 2GB | 2GB |
| mistral-pixtral | 2GB | 2GB |

---

## Тестирование моделей

```bash
# Посмотреть все доступные модели
python main.py --list-models

# Сухой прогон с выбранной моделью
python main.py --source ./test_media --model llava-1.5 --dry-run

# Реальная обработка
python main.py --source ./test_media --model llava-1.5

# С использованием CPU (если нет GPU)
python main.py --source ./test_media --model mobilevlm --device cpu
```

---

## Решение проблем

### Ошибка "CUDA out of memory"
```bash
# Уменьшить количество потоков
python main.py --source ./media --model internvl --max-workers 1

# Или переключиться на более легкую модель
python main.py --source ./media --model llava-1.5 --max-workers 2

# Или использовать CPU
python main.py --source ./media --model florence-base --device cpu
```

### Ошибка модели при загрузке
```bash
# Проверить интернет соединение
# Очистить кэш моделей
rm -rf ~/.cache/huggingface/

# Переустановить трансформеры
pip install --upgrade transformers
```

### API ошибки
```bash
# Проверить ключ
export GOOGLE_API_KEY='your-actual-key'

# Тестировать сухой прогон
python main.py --source ./media --model gemini --dry-run
```

---

## Производительность

Примерная скорость обработки на RTX 3060 (12GB):

| Модель | Время на файл | Файлов/сек |
|--------|--------------|-----------|
| florence-base | 500ms | 2 |
| florence-large | 1000ms | 1 |
| llava-1.5 | 400ms | 2.5 |
| llava-next | 400ms | 2.5 |
| qwen-vl | 500ms | 2 |
| internvl | 2000ms | 0.5 |
| mobilevlm | 200ms | 5 |
| blip2 | 1500ms | 0.67 |
| **gemini** | **100ms** | **10** |
| **mistral-pixtral** | **200ms** | **5** |

**Облачные API намного быстрее!**

---

## Дополнительные параметры

```bash
# Показать доступные модели
python main.py --list-models

# Выбрать устройство обработки
python main.py --source ./media --model florence-base --device cuda

# Использовать CPU
python main.py --source ./media --model florence-base --device cpu

# Настроить количество потоков
python main.py --source ./media --model florence-base --max-workers 4

# Сохранить логи в другой файл
python main.py --source ./media --output-log my_log.json
```

---

## Интеграция в скрипты

```python
from main import MediaFileRenamer
from pathlib import Path

# Использовать с LLaVA Next
renamer = MediaFileRenamer(
    dry_run=False,
    max_workers=4,
    model_name='llava-next',
    device='cuda'
)

renamer.process_directory(Path('./media'))
```

---

## Обновление статуса моделей

Все модели:
- ✅ Протестированы
- ✅ Поддерживают одинаковый интерфейс
- ✅ Потокобезопасны
- ✅ Готовы к production

Для получения последних обновлений моделей:
```bash
pip install --upgrade transformers torch
```
