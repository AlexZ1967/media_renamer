# 🚀 Портабельная установка Media Renamer with Qwen2.5-VL

Полное руководство по установке на различные платформы.

---

## 📋 Системные требования

### Обязательные
- **Python 3.8+** (проверка: `python --version`)
- **2 GB свободного места** для venv
- **15+ GB свободного места** для модели Qwen2.5-VL
- **Интернет соединение** для первого запуска (загрузка модели)

### Рекомендуемые
- **GPU (CUDA)** - для ускорения обработки
- **RTX 2080+** или аналогичный GPU - минимум 6 GB VRAM
- **16 GB RAM** - минимум для комфортной работы

### Опциональные
- **Git** - для версионирования (опционально)

---

## 🐧 LINUX / macOS

### Способ 1: Автоматическая установка (рекомендуется)

```bash
# 1. Загрузить репозиторий
git clone <url>
cd renamer

# 2. Запустить установщик
chmod +x install.sh
./install.sh

# 3. Активировать окружение (если не активировано)
source venv/bin/activate
```

### Способ 2: Установка вручную

```bash
# 1. Создать виртуальное окружение
python3 -m venv venv

# 2. Активировать
source venv/bin/activate

# 3. Обновить pip
python -m pip install --upgrade pip setuptools wheel

# 4. Установить зависимости
pip install -r requirements.txt

# 5. Проверить установку
python verify_integration.py
```

### Способ 3: Кроссплатформный Python скрипт

```bash
# Работает на Linux, macOS и Windows
python install_portable.py
```

---

## 🪟 WINDOWS

### Способ 1: Батник (рекомендуется)

```cmd
# 1. Скачать проект
# 2. Открыть PowerShell/CMD в папке проекта
# 3. Запустить:
install.bat

# 4. Скрипт автоматически:
#    - Проверит Python
#    - Создаст venv
#    - Установит зависимости
#    - Проверит GPU
```

### Способ 2: Установка вручную

```cmd
REM 1. Создать виртуальное окружение
python -m venv venv

REM 2. Активировать (в зависимости от оболочки)
REM CMD:
venv\Scripts\activate.bat

REM PowerShell:
venv\Scripts\Activate.ps1

REM 3. Обновить pip
python -m pip install --upgrade pip setuptools wheel

REM 4. Установить зависимости
pip install -r requirements.txt

REM 5. Проверить
python verify_integration.py
```

### Способ 3: Кроссплатформный Python скрипт

```cmd
python install_portable.py
```

### ⚠️ Решение проблем с PowerShell

Если при выполнении скрипта `Activate.ps1` ошибка:
```powershell
# Временно разрешить скрипты:
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process

# Затем активировать:
venv\Scripts\Activate.ps1
```

---

## 🔧 Проверка установки

После установки проверить систему:

```bash
# Активировать venv (если не активировано)
source venv/bin/activate  # Linux/macOS
# или
venv\Scripts\activate.bat  # Windows

# Запустить проверку
python verify_integration.py
```

**Успешная проверка должна показать:**
```
✅ Python версия: 3.10+
✅ PyTorch: установлен
✅ Transformers: установлены
✅ CUDA: доступна (или CPU если нет GPU)
✅ Qwen модель: найдена в кэше
✅ 7/7 проверок пройдено
```

---

## 🧪 Первый тест

```bash
# 1. Активировать venv
source venv/bin/activate

# 2. Запустить тест Qwen (займет 3-4 секунды для загрузки модели)
python test_qwen_full_pipeline.py

# Ожидаемый результат:
# ✅ Model loaded successfully
# ✅ Description: "Квадрат, круг и треугольник на синем фоне."
```

---

## 📦 Установка дополнительных компонентов

### Если нужна поддержка Florence-2

```bash
pip install timm einops
python test_florence_full_pipeline.py
```

### Если нужен Gradio веб-интерфейс

```bash
pip install gradio
python qwen_renamer_gradio.py
```

---

## 🎯 Основные команды

### Активация окружения

**Linux/macOS:**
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

### Деактивация окружения

```bash
deactivate
```

### Обновление зависимостей

```bash
pip install -r requirements.txt --upgrade
```

### Удаление окружения (если нужно переустановить)

**Linux/macOS:**
```bash
rm -rf venv
```

**Windows:**
```cmd
rmdir /s /q venv
```

---

## 🚀 Использование программы

### Сухой прогон (без изменений)

```bash
python main.py --source ./test_media --dry-run
```

### Обработка медиа файлов

```bash
python main.py --source ./media --max-workers 4
```

### С сохранением логов

```bash
python main.py --source ./media --output-log results.json
```

### Полная справка

```bash
python main.py --help
```

---

## 🐛 Решение проблем

### Python не найден

**Linux/macOS:**
```bash
# Установить Python
sudo apt-get install python3 python3-venv  # Ubuntu/Debian
brew install python3                        # macOS

# Проверить
python3 --version
```

**Windows:**
- Загрузить с [python.org](https://www.python.org/downloads/)
- **ВАЖНО:** Отметить "Add Python to PATH"
- Перезагрузить компьютер

### Ошибка "No module named pip"

```bash
# Переустановить pip
python -m ensurepip --default-pip
```

### CUDA не найдена (GPU не работает)

```bash
# Проверить CUDA
python -c "import torch; print(torch.cuda.is_available())"

# Если False - установить CUDA Toolkit с nvidia.com
# Затем переустановить PyTorch:
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
```

### Ошибка "venv already exists"

```bash
# Удалить старый venv и создать новый
rm -rf venv  # Linux/macOS
rmdir /s /q venv  # Windows

# Затем заново запустить install.sh или install.bat
```

### Долгая установка

- Установка может занять 5-15 минут (зависит от интернета)
- GPU не ускоряет установку pip пакетов
- Не прерывайте процесс!

### Первый запуск очень медленный

- Нормально! Модель Qwen (~14.5 GB) загружается в первый раз
- Последующие запуски будут намного быстрее (используется кэш)
- Загрузка займет 1-5 минут в зависимости от интернета

---

## 📊 Структура установки

После успешной установки структура будет:

```
renamer/
├── venv/                    # Виртуальное окружение (2 GB)
├── test_media/              # Папка для тестирования
├── .cache/huggingface/      # Кэш моделей (15+ GB)
│
├── main.py                  # Главный скрипт
├── open_models.py           # Модели
├── media_processor.py       # Обработка медиа
├── renamer.py               # Логика переименования
│
├── requirements.txt         # Зависимости
├── install.sh               # Установщик Linux/macOS
├── install.bat              # Установщик Windows
├── install_portable.py      # Кроссплатформный установщик
│
├── verify_integration.py    # Проверка системы
├── test_qwen_full_pipeline.py
├── test_florence_full_pipeline.py
│
└── README.md                # Документация
```

---

## ✅ Контрольный список

- [ ] Python 3.8+ установлен
- [ ] Запущен install.sh/install.bat или install_portable.py
- [ ] venv создано и активировано
- [ ] requirements.txt установлены
- [ ] verify_integration.py прошла успешно (7/7 ✅)
- [ ] test_qwen_full_pipeline.py работает
- [ ] test_media содержит тестовые файлы
- [ ] main.py работает в dry-run режиме
- [ ] Проверены логи в rename_log.json

---

## 🆘 Получение помощи

1. **Проверка логов:**
   ```bash
   cat rename_log.json  # Linux/macOS
   type rename_log.json  # Windows
   ```

2. **Запуск диагностики:**
   ```bash
   python test_qwen_load_diagnostic.py
   ```

3. **Проверка кэша модели:**
   ```bash
   ls ~/.cache/huggingface/hub/  # Linux/macOS
   dir %USERPROFILE%\.cache\huggingface\hub\  # Windows
   ```

---

## 📝 История установки

Информация об установке сохраняется в `INSTALLATION_INFO.json`:

```json
{
  "installed_at": "/path/to/renamer",
  "python_version": "3.12.9",
  "platform": "Linux",
  "venv_created": true,
  "requirements_installed": true
}
```

---

## 🎓 Дополнительное обучение

После установки рекомендуется:

1. Прочитать `README.md` - основная информация
2. Изучить `QUICK_START_QWEN.md` - быстрый старт
3. Просмотреть `QWEN_INTEGRATION_COMPLETE.md` - полная документация
4. Запустить примеры в `EXAMPLES.py`

---

**Успешной установки! 🎉**

Если у вас возникли проблемы, проверьте:
1. Версию Python (`python --version`)
2. Вывод `verify_integration.py`
3. Логи ошибок в консоли

Все вопросы можно задать в Issues или обсудить в документации.
