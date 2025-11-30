# 📦 Портативная Установка и Использование

## 🗺️ НАВИГАЦИЯ ПО ДОКУМЕНТАЦИИ

**Новичок?** → Читайте [INSTALLERS_QUICK_REFERENCE.md](INSTALLERS_QUICK_REFERENCE.md) (1 мин)  
**Хотите установить?** → Читайте [INSTALLATION_QUICK.md](INSTALLATION_QUICK.md) (2 мин)  
**Нужно полное руководство?** → Читайте [PORTABLE_INSTALLATION.md](PORTABLE_INSTALLATION.md) (10 мин)  
**Интересует техническая сторона?** → Читайте [PORTABLE_INSTALLERS_FULL.md](PORTABLE_INSTALLERS_FULL.md) (15 мин)  

---

## 🚀 ТРИ СПОСОБА УСТАНОВКИ

### 1️⃣ САМЫЙ ПРОСТОЙ (для всех)
```bash
python setup.py
```
✅ Автоматически определит вашу ОС и запустит нужный установщик

### 2️⃣ СПЕЦИФИЧНЫЙ ДЛЯ ВАШЕЙ ОС
```bash
./install.sh          # Linux/macOS
install.bat           # Windows
```

### 3️⃣ РЕЗЕРВНЫЙ ВАРИАНТ
```bash
python install_portable.py
```

---

## 📚 ВСЕ ДОКУМЕНТЫ

### Для быстрого старта (1-2 минуты)
- [INSTALLERS_QUICK_REFERENCE.md](INSTALLERS_QUICK_REFERENCE.md) - Быстрая справка
- [INSTALLATION_QUICK.md](INSTALLATION_QUICK.md) - Краткая инструкция

### Для пользователей (5-10 минут)
- [PORTABLE_INSTALLATION.md](PORTABLE_INSTALLATION.md) - Полное руководство
- [PORTABLE_INSTALLERS.md](PORTABLE_INSTALLERS.md) - Описание установщиков

### Для разработчиков (15+ минут)
- [PORTABLE_INSTALLERS_FULL.md](PORTABLE_INSTALLERS_FULL.md) - Подробная документация
- [PORTABLE_INSTALLERS_SUMMARY.md](PORTABLE_INSTALLERS_SUMMARY.md) - Итоговая сводка
- [PORTABLE_SETUP_FINAL_REPORT.md](PORTABLE_SETUP_FINAL_REPORT.md) - Финальный отчет

---

## 🎯 БЫСТРЫЙ СТАРТ (3 КОМАНДЫ)

```bash
# 1. Установка
python setup.py

# 2. Активация окружения
source venv/bin/activate

# 3. Использование
python main.py --help
```

---

## � ФАЙЛЫ УСТАНОВЩИКОВ

| Файл | Размер | Платформа | Как запустить |
|------|--------|-----------|---------------|
| setup.py | 7.7 KB | Все | `python setup.py` |
| install.sh | 9.7 KB | Linux/macOS | `./install.sh` |
| install.bat | 8.0 KB | Windows | `install.bat` |
| install_portable.py | 17 KB | Все | `python install_portable.py` |

---

## ✅ ЧТО ПРОИСХОДИТ ПРИ УСТАНОВКЕ

Это будет:
1. ✓ Проверить наличие Python в системе
2. ✓ Создать виртуальное окружение `venv/`
3. ✓ Установить все зависимости (torch, transformers и т.д.)

⏱️ **Время установки:** 5-15 минут (зависит от скорости интернета)

### Этап 2: Использование программы

После установки вы можете запускать программу портативно:

**Linux/macOS:**
```bash
./run.sh [аргументы]
```

**Windows:**
```cmd
run.bat [аргументы]
```

Примеры:

```bash
# Список доступных моделей
./run.sh --list-models

# Сухой прогон (проверка без изменений)
./run.sh --source ./test_media --model florence-base --dry-run

# Реальная обработка с логированием
./run.sh --source ./test_media --model florence-base --output-log results.json

# Быстрая обработка (4 потока)
./run.sh --source ./test_media --max-workers 4
```

### Этап 3: Если нужен полный контроль

Вы можете активировать окружение вручную:

**Linux/macOS:**
```bash
source venv/bin/activate
python main.py --source ./test_media --dry-run
deactivate  # когда закончили
```

**Windows:**
```cmd
venv\Scripts\activate.bat
python main.py --source ./test_media --dry-run
deactivate  # когда закончили
```

## 📁 Структура портативного проекта

```
renamer/
├── venv/                          # ← Виртуальное окружение с Python
│   ├── bin/ (Linux/macOS)         #    или Scripts/ (Windows)
│   │   └── python                 # ← Python интерпретатор
│   ├── lib/
│   │   └── python3.12/site-packages/
│   │       ├── torch/             # PyTorch
│   │       ├── transformers/       # Transformers
│   │       └── ...                # Другие библиотеки
│   └── ...
├── setup.sh                       # Скрипт установки (Linux/macOS)
├── setup.bat                      # Скрипт установки (Windows)
├── run.sh                         # Запуск программы (Linux/macOS)
├── run.bat                        # Запуск программы (Windows)
├── main.py                        # Основная программа
├── requirements.txt               # Список зависимостей
├── test_media/                    # Папка с тестовыми изображениями
└── ...
```

## 💾 Размер проекта

| Компонент | Размер |
|-----------|--------|
| Исходный код | ~500 KB |
| Виртуальное окружение (venv) | ~5-8 GB |
| Кэш моделей (при первом использовании) | ~10-20 GB |
| **Итого** | **~15-30 GB** |

⚠️ **Важно:** После установки папка `venv/` будет содержать:
- Python интерпретатор
- Все библиотеки (torch, transformers и т.д.)
- Кэш загруженных моделей

## 🔄 Обновление зависимостей

Если вы добавили новую зависимость и хотите обновить `requirements.txt`:

```bash
source venv/bin/activate
pip install new_package
pip freeze > requirements.txt
deactivate
```

Или просто переустановите всё заново:

```bash
./setup.sh
```

## ⚠️ Возможные проблемы и решения

### Проблема: "Python не найден"

**Решение:** Установите Python 3.8+ с сайта https://www.python.org/

### Проблема: "Permission denied: './setup.sh'"

**Решение:**
```bash
chmod +x setup.sh run.sh
```

### Проблема: "venv не активируется"

**Решение:** Проверьте, что вы в правильной директории:
```bash
ls -la setup.sh  # Должен быть виден файл setup.sh
source venv/bin/activate  # Активируйте вручную
```

### Проблема: "CUDA out of memory"

**Решение:** Используйте CPU вместо GPU:
```bash
./run.sh --source ./test_media --device cpu --model florence-base
```

### Проблема: Программа медленная на первый раз

**Решение:** Это нормально! При первом использовании модели загружаются с Hugging Face Hub. Это может занять 5-15 минут.

## 🎯 Рекомендуемые команды

```bash
# Первичная проверка (сухой прогон)
./run.sh --source ./test_media --model florence-base --dry-run --max-workers 2

# Обработка с логированием
./run.sh --source ./my_photos --model florence-base --output-log results.json --max-workers 4

# Быстрая обработка на CPU (для слабых GPU)
./run.sh --source ./my_photos --device cpu --model florence-base --max-workers 2

# Список всех моделей
./run.sh --list-models

# Справка по аргументам
./run.sh --help
```

## 📦 Распространение проекта

Если вы хотите распространить проект после установки:

### Вариант 1: С виртуальным окружением (большой размер)
```bash
# Архивировать вместе с venv (~15-30 GB)
tar -czf renamer-portable.tar.gz renamer/
```

### Вариант 2: Без виртуального окружения (компактный)
```bash
# Удалить venv перед архивированием
rm -rf renamer/venv

# Архивировать только исходный код (~500 KB)
tar -czf renamer-source.tar.gz renamer/

# Пользователь распакует и запустит: ./setup.sh
```

## 🌍 Использование на разных ОС

| ОС | Команда установки | Команда запуска |
|----|------------------|-----------------|
| Linux | `./setup.sh` | `./run.sh` |
| macOS | `./setup.sh` | `./run.sh` |
| Windows | `setup.bat` | `run.bat` |

## 📝 Логирование

При запуске программа автоматически создаёт логи:

```
rename_log.json  # ← Основной лог операций
```

Для кастомного лога:
```bash
./run.sh --source ./test_media --output-log my_results.json
```

## 💡 Советы

1. **Первый запуск:** Используйте `--dry-run` для проверки перед реальной обработкой
   ```bash
   ./run.sh --source ./test_media --dry-run
   ```

2. **GPU vs CPU:** Если GPU недостаточно мощный, используйте CPU:
   ```bash
   ./run.sh --device cpu --source ./test_media
   ```

3. **Параллельная обработка:** Увеличивайте `--max-workers` для ускорения (но не больше ядер CPU):
   ```bash
   ./run.sh --max-workers 8 --source ./test_media
   ```

4. **Тестирование:** Всегда тестируйте на маленьком наборе:
   ```bash
   ./run.sh --source ./test_media --dry-run --max-workers 1
   ```

---

**Версия:** 1.0  
**Дата обновления:** 27 ноября 2025  
**Поддержка:** Linux, macOS, Windows (Python 3.8+)
