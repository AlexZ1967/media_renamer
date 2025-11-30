"""
Решение для ошибки: 'Florence2ForConditionalGeneration' object has no attribute '_supports_sdpa'

ВЕРСИЯ ВАШЕЙ СИСТЕМЫ:
- PyTorch: 2.8.0+cu129 (отлично!)
- Transformers: необходимо обновить до 4.37.0 или выше
"""

# ====================================================================
# ПРОБЛЕМА
# ====================================================================
# AttributeError: 'Florence2ForConditionalGeneration' object has no attribute '_supports_sdpa'
#
# Это проблема совместимости между версиями PyTorch и Transformers.
# У вас новая версия PyTorch, но старая версия Transformers.

# ====================================================================
# БЫСТРОЕ РЕШЕНИЕ (ДЛЯ ВАШЕЙ КОНФИГУРАЦИИ)
# ====================================================================

print("""
У вас установлена отличная версия PyTorch (2.8.0+cu129).
Просто обновите Transformers:

    pip install --upgrade transformers>=4.37.0

После этого запустите:

    python main.py --source ./test_media --dry-run --max-workers 1

""")

# ====================================================================
# РЕШЕНИЕ 1: ОБНОВЛЕНИЕ TRANSFORMERS (РЕКОМЕНДУЕТСЯ)
# ====================================================================

print("""
Обновите Transformers до совместимой версии:

    pip install --upgrade 'transformers>=4.37.0'

Или установите вместе со всеми зависимостями:

    pip install --upgrade transformers opencv-python pillow tqdm numpy

Проверьте версию после установки:

    python -c "import transformers; print('Transformers:', transformers.__version__)"

""")

# ====================================================================
# РЕШЕНИЕ 2: ИСПОЛЬЗОВАНИЕ CPU (РЕЗЕРВНОЕ РЕШЕНИЕ)
# ====================================================================

print("""
Если обновление не поможет, используйте CPU:

    python main.py --source ./test_media --device cpu --dry-run

Это медленнее, но работает с большинством конфигураций.

""")

# ====================================================================
# РЕШЕНИЕ 3: ИСПОЛЬЗОВАНИЕ МЕНЬШЕЙ МОДЕЛИ (БАЗОВОЙ)
# ====================================================================

print("""
В config.py модель уже изменена на базовую:

    FLORENCE_MODEL_ID = "microsoft/Florence-2-base"

Это версия меньшего размера, которая требует меньше памяти
и совместима со старыми версиями Transformers.

Если нужна большая модель (лучше качество):

    FLORENCE_MODEL_ID = "microsoft/Florence-2-large"

""")

# ====================================================================
# ПРОВЕРКА ВЕРСИЙ
# ====================================================================

print("""
Проверьте текущие версии:

    python -c "import torch; import transformers; print(f'PyTorch: {torch.__version__}'); print(f'Transformers: {transformers.__version__}')"

Ваша конфигурация:
    ✓ PyTorch: 2.8.0+cu129 (отлично!)
    ✓ Transformers: необходимо 4.37.0 или выше

""")

# ====================================================================
# ЧТО БЫЛО ИЗМЕНЕНО В КОДЕ
# ====================================================================

print("""
В файле florence_model.py были внесены следующие улучшения:

1. Добавлен параметр attn_implementation="eager" при загрузке модели
   Это указывает использовать "eager" внимание вместо SDPA

2. Добавлена обработка ошибок ImportError для лучших сообщений

3. Улучшена функция _clean_description() для более надежной очистки

4. Добавлена обработка torch.cuda.OutOfMemoryError

5. Добавлена очистка кэша CUDA после выгрузки модели

Все эти изменения обеспечивают совместимость с разными версиями PyTorch.

""")

# ====================================================================
# ПОЛНЫЙ ПРОЦЕСС ИСПРАВЛЕНИЯ (для вас)
# ====================================================================

print("""
Пошаговое исправление для вашей системы:

1. Обновите Transformers:
   pip install --upgrade 'transformers>=4.37.0'

2. Проверьте версию:
   python -c "import transformers; print(transformers.__version__)"

3. Запустите сухой прогон:
   python main.py --source ./test_media --dry-run --max-workers 1

4. Если работает, запустите обработку:
   python main.py --source ./test_media --max-workers 2

5. Используйте GPU (у вас есть CUDA):
   python main.py --source ./test_media --device cuda --max-workers 4

""")

# ====================================================================
# ЕСЛИ НИЧЕГО НЕ ПОМОГАЕТ
# ====================================================================

print("""
Если после обновления Transformers ошибка все еще возникает:

1. Удалите кэш моделей:
   rm -rf ~/.cache/huggingface/

2. Переустановите все зависимости:
   pip install --upgrade pip
   pip uninstall transformers -y
   pip install 'transformers>=4.37.0'

3. Используйте CPU вместо GPU (если GPU вызывает проблемы):
   python main.py --source ./test_media --device cpu --dry-run

4. Попробуйте с меньшим количеством потоков:
   python main.py --source ./test_media --max-workers 1 --dry-run

""")

# ====================================================================
# ОПТИМИЗАЦИЯ ДЛЯ ВАШЕЙ GPU
# ====================================================================

print("""
У вас хорошая GPU (CUDA 12.9), используйте это:

ДЛЯ ИЗОБРАЖЕНИЙ:
    python main.py --source ./test_media --max-workers 4 --device cuda

ДЛЯ ВИДЕО:
    python main.py --source ./test_media --max-workers 2 --device cuda

ДЛЯ БОЛЬШОЙ КОЛЛЕКЦИИ:
    python main.py --source ./test_media --max-workers 8 --device cuda

ДЛЯ ТЕСТИРОВАНИЯ (только 1 поток):
    python main.py --source ./test_media --max-workers 1 --device cuda --dry-run

""")
