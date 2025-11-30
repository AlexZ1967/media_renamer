# 📖 ПОРТАБЕЛЬНЫЕ УСТАНОВЩИКИ

## 🎯 Что такое портабельная установка?

Портабельная версия программы **не требует** предварительной установки Python или других зависимостей. Всё необходимое находится в этой папке и будет установлено автоматически!

---

## 🚀 Три способа установки

### 1️⃣ РЕКОМЕНДУЕТСЯ: Автоматический выбор установщика

```bash
python setup.py
```

**Что происходит:**
- Автоматически определяется ваша ОС (Linux/macOS/Windows)
- Выбирается оптимальный установщик для вашей платформы
- Всё остальное делается автоматически

**⏱️ Займет:** 5-10 минут

---

### 2️⃣ Специфичный установщик для вашей ОС

#### Linux / macOS
```bash
chmod +x install.sh
./install.sh
```

#### Windows
```cmd
install.bat
```

---

### 3️⃣ Кроссплатформный Python установщик

```bash
# Работает на всех платформах!
python install_portable.py
```

---

## 📋 Файлы установщиков

| Файл | Платформа | Тип | Описание |
|------|-----------|-----|---------|
| `setup.py` | Все | Python | Автоматический выбор установщика |
| `install.sh` | Linux/macOS | Bash | Специализированный установщик |
| `install.bat` | Windows | Batch | Специализированный установщик |
| `install_portable.py` | Все | Python | Универсальный установщик |

---

## ✅ Что происходит при установке?

1. **Проверка** - Проверяется наличие Python 3.8+
2. **venv** - Создается изолированное окружение
3. **pip** - Обновляется pip, setuptools, wheel
4. **Пакеты** - Устанавливаются все зависимости из requirements.txt
5. **GPU** - Проверяется наличие CUDA/GPU (опционально)
6. **Тестирование** - Запускается финальная проверка (7/7 тестов)

---

## 🔧 После установки

### Активация окружения

**Linux / macOS:**
```bash
source venv/bin/activate
```

**Windows (CMD):**
```cmd
venv\Scripts\activate.bat
```

**Windows (PowerShell):**
```powershell
venv\Scripts\Activate.ps1
```

### Первый запуск (проверка)

```bash
python test_qwen_full_pipeline.py
```

Ожидаемый результат:
```
✅ Model loaded successfully
Description: "Квадрат, круг и треугольник на синем фоне."
```

### Использование программы

```bash
# Проверка (без изменений)
python main.py --source ./test_media --dry-run

# Реальная обработка
python main.py --source ./photos --max-workers 4
```

---

## 📊 Структура после установки

```
renamer/
├── venv/                      # Изолированное окружение (2 GB)
│   ├── bin/activate           # Скрипт активации (Linux/macOS)
│   ├── Scripts/activate.bat   # Скрипт активации (Windows)
│   ├── lib/                   # Python пакеты
│   └── ...
│
├── .cache/huggingface/        # Кэш моделей (15+ GB)
│   └── hub/models/            # Загруженные модели
│
├── setup.py                   # Главный установщик
├── install.sh                 # Установщик Linux/macOS
├── install.bat                # Установщик Windows
├── install_portable.py        # Кроссплатформный установщик
│
├── main.py                    # Главная программа
├── open_models.py             # Qwen2.5-VL модель
├── media_processor.py         # Обработка медиа
├── renamer.py                 # Переименование
│
├── verify_integration.py      # Проверка системы (7 тестов)
├── test_qwen_full_pipeline.py # Полный тест Qwen
│
└── INSTALLATION_QUICK.md      # Краткая инструкция
```

---

## 🎯 Быстрая справка

| Команда | Что делает |
|---------|-----------|
| `python setup.py` | Установка (автоматический выбор) |
| `python install_portable.py` | Установка (кроссплатформная) |
| `source venv/bin/activate` | Активация окружения (Linux/macOS) |
| `venv\Scripts\activate.bat` | Активация окружения (Windows) |
| `python verify_integration.py` | Проверка системы |
| `python test_qwen_full_pipeline.py` | Тест Qwen модели |
| `python main.py --help` | Справка |

---

## 🐛 Решение проблем

### Python не найден
```bash
# Установить Python 3.8+
# Linux: sudo apt-get install python3 python3-venv
# macOS: brew install python3
# Windows: https://www.python.org/downloads/
```

### Ошибка "venv already exists"
```bash
# Удалить старый venv
rm -rf venv              # Linux/macOS
rmdir /s /q venv         # Windows

# Переустановить
python setup.py
```

### CUDA не найдена (GPU)
```bash
# Проверить
python -c "import torch; print(torch.cuda.is_available())"

# Установить CUDA Toolkit с nvidia.com
# Потом переустановить PyTorch
```

### Долгая установка
- Это нормально! Первый запуск может занять 5-15 минут
- Модель Qwen (~14.5 GB) загружается в первый раз
- Последующие запуски будут быстрыми

---

## 📚 Дополнительная информация

- **INSTALLATION_QUICK.md** - Краткое руководство (2 мин)
- **PORTABLE_INSTALLATION.md** - Подробное руководство (10 мин)
- **README.md** - Основная документация
- **QUICK_START_QWEN.md** - Быстрый старт с Qwen
- **QWEN_INTEGRATION_COMPLETE.md** - Техническая документация

---

## ✨ Преимущества портабельной установки

✅ **Автоматическая** - Всё сделается само  
✅ **Безопасная** - Изолированное окружение  
✅ **Портативная** - Работает везде  
✅ **Быстрая** - 5-10 минут на установку  
✅ **Надежная** - Проверка на каждом шаге  

---

**Начните установку:**

```bash
python setup.py
```

**Или выберите напрямую:**

```bash
./install.sh          # Linux/macOS
install.bat           # Windows
python install_portable.py  # Любая платформа
```
