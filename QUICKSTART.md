# 🎯 Быстрый старт — Портативная версия

## ⚡ За 30 секунд

### Шаг 1: Активируйте окружение

```bash
source venv/bin/activate
```

### Шаг 2: Запустите программу

```bash
# Список моделей
./run.sh --list-models

# Сухой прогон (проверка)
./run.sh --source ./test_media --model florence-base --dry-run

# Реальная обработка
./run.sh --source ./test_media --model florence-base

# Управление длиной и языком имен
./run.sh --source ./test_media --model qwen2.5-vl --max-filename-length 50 --filename-length-buffer 10 --name-language en
# (варианты языка: en | ru | ru-translit; для florence язык принудительно en)
```

---

## 📦 Что есть в проекте

| Файл | Назначение |
|------|-----------|
| `setup.sh` / `setup.bat` | **Первичная установка** (запуск один раз) |
| `run.sh` / `run.bat` | **Портативный запуск** программы |
| `main.py` | Основной скрипт программы |
| `requirements.txt` | Список всех зависимостей |
| `venv/` | **Виртуальное окружение** (Python + библиотеки) |
| `test_media/` | Папка с тестовыми изображениями |

---

## 🚀 Портативное использование (везде одинаково)

### Linux / macOS

```bash
./run.sh --source ./my_photos --model florence-base --dry-run
```

### Windows

```cmd
run.bat --source ./my_photos --model florence-base --dry-run
```

---

## 💡 Полезные команды

```bash
# Активировать окружение
source venv/bin/activate  # Linux/macOS
venv\Scripts\activate.bat # Windows

# Список моделей
./run.sh --list-models

# Справка
./run.sh --help

# Сухой прогон (безопасно)
./run.sh --source ./photos --dry-run

# Реальная обработка
./run.sh --source ./photos --max-workers 4

# На CPU (если GPU слабая)
./run.sh --device cpu --source ./photos

# Деактивировать окружение
deactivate
```

---

## 📚 Документация

- **`README.md`** — Полный README
- **`PORTABLE_GUIDE.md`** — Подробное руководство по портативной версии
- **`VENV_SETUP.md`** — Информация об окружении
- **`QWEN_VL_STATUS.md`** — Статус проблем с Qwen-VL

---

## ✅ Окружение готово к использованию!

Всё, что нужно (Python 3.12 + все библиотеки), находится в папке `venv/`.  
Вы можете копировать этот проект на любой компьютер и он будет работать!

```bash
./run.sh --source ./test_media --model florence-base --dry-run
```

**Готово! 🎉**
