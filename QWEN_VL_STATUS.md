# Qwen-VL Integration Status

## Текущая ситуация (27 ноября 2025)

Попытка интегрировать модель **Qwen-VL** в проект встретила несколько технических препятствий.

### Проблемы при загрузке Qwen-VL

1. **Pipeline не поддерживает Qwen-VL**
   - Модель использует кастомный класс конфигурации `QWenConfig`
   - Стандартный `AutoModelForVision2Seq` из transformers не знает об этом классе
   - Ошибка: "Unrecognized configuration class QWenConfig for AutoModel"

2. **Несовместимость `transformers_stream_generator`**
   - Пакет требует старый класс `BeamSearchScorer` из transformers
   - В новых версиях transformers (>=4.40) этот класс был удалён/переименован
   - Пришлось удалить `transformers_stream_generator` из зависимостей

3. **Недостающие зависимости модели**
   - Qwen-VL требует дополнительные пакеты: `matplotlib`, `einops`
   - Репозиторий модели имеет кастомный код, требующий специального обращения

### Альтернативные решения

#### ✅ Рекомендуется использовать:

**1. Florence (текущее решение)**
```bash
python main.py --source ./test_media --model florence-base --dry-run
```
- ✓ Работает стабильно и надёжно
- ✓ Хороший баланс скорости и качества описаний
- ✓ Встроена в трансформеры без дополнительных проблем

**2. BLIP-2 (альтернатива)**
```bash
python main.py --source ./test_media --model blip-2 --dry-run
```
- ✓ Хорошо поддерживается transformers
- ✓ Компактная модель (~7B параметров)
- ✓ Качественные описания

#### ⚠️ Не рекомендуется (тяжёлые/нестабильные):

- **LLaVA-1.5, LLaVA-Next** — требуют >23 ГБ VRAM на GPU (CUDA OOM)
- **MobileVLM** — репозиторий недоступен/заблокирован (401 ошибка)
- **Qwen-VL** — требует специального пути загрузки (не работает со стандартными AutoModel)
- **InternVL** — ещё не протестирована, может быть нестабильна

### Как исправить Qwen-VL (для продвинутых)

Если вы хотите использовать Qwen-VL, есть несколько вариантов:

**Вариант 1: Использовать HuggingFace Inference API**
```bash
pip install huggingface_hub
export HF_TOKEN="your_huggingface_token"
python main.py --source ./test_media --model qwen-vl-api
```
Требует токен доступа к HF, но избегает локальных проблем с загрузкой.

**Вариант 2: Использовать Qwen-VL-Chat (новая версия)**
Попробовать загрузить `Qwen/Qwen-VL-Chat` вместо `Qwen/Qwen-VL`:
- Может иметь улучшенный код для совместимости
- Требует тестирования

**Вариант 3: Установить старую версию transformers**
```bash
pip install transformers==4.35.2
```
Может помочь с совместимостью, но риск забить проект на старую версию.

### Итог

**Для текущего проекта рекомендуется:**
- ✅ Использовать **Florence** (default) или **BLIP-2**
- ✅ Все остальные модели работают через API (Google Gemini, Mistral Pixtral)
- ❌ Не пытаться локально загружать тяжёлые VLM без достаточного VRAM

### Команды для проверки

```bash
# Активировать виртуальное окружение
source ./venv/bin/activate

# Список доступных моделей
python main.py --list-models

# Тест с Florence (рекомендуется)
python main.py --source ./test_media --model florence-base --dry-run --max-workers 2

# Тест с BLIP-2
python main.py --source ./test_media --model blip-2 --dry-run --max-workers 1
```

---
**Дата:** 27 ноября 2025  
**Автор:** Copilot  
**Статус:** Qwen-VL требует специального подхода, в основном проекте используются Florence/BLIP-2/API
