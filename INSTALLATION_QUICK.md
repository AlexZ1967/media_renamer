# 📖 QUICK INSTALLATION GUIDE

## 🐧 Linux / macOS

```bash
# 1. Клонировать репозиторий
git clone <url>
cd renamer

# 2. Запустить установщик
chmod +x install.sh
./install.sh

# 3. Готово! Следуйте инструкциям на экране
```

## 🪟 Windows

```cmd
# 1. Загрузить проект
# 2. Открыть CMD/PowerShell в папке проекта
# 3. Запустить:

install.bat

# 4. Готово! Следуйте инструкциям на экране
```

## 🖥️ Любая платформа (универсальный способ)

```bash
# Работает на Linux, macOS и Windows
python install_portable.py
```

---

## ✅ Проверка установки

```bash
# Активировать окружение
source venv/bin/activate  # Linux/macOS
# или
venv\Scripts\activate.bat  # Windows

# Проверить систему
python verify_integration.py

# Результат: 7/7 ✅ - готово!
```

---

## 🎯 Первый тест

```bash
# Запустить тест
python test_qwen_full_pipeline.py

# Ожидаемый результат:
# ✅ Model loaded successfully
# Description: "Квадрат, круг и треугольник на синем фоне."
```

---

## 🚀 Использование

```bash
# Сухой прогон (проверка без изменений)
python main.py --source ./test_media --dry-run --max-filename-length 50 --name-language en

# Реальная обработка
python main.py --source ./media --max-workers 4 --max-filename-length 50 --name-language en
# Дополнительно: --filename-length-buffer 10, --name-language ru | ru-translit (для Florence язык принудительно en)

# Справка
python main.py --help
```

---

## 📚 Полная документация

- **PORTABLE_INSTALLATION.md** - Подробное руководство установки
- **QUICK_START_QWEN.md** - Быстрый старт
- **QWEN_INTEGRATION_COMPLETE.md** - Полная техническая документация
- **README.md** - Основная информация о проекте

---

## 🆘 Проблемы?

```bash
# Проверить систему
python verify_integration.py

# Диагностика
python test_qwen_load_diagnostic.py

# Посмотреть логи
cat rename_log.json  # Linux/macOS
type rename_log.json  # Windows
```

**Займет 2-5 минут. Наслаждайтесь! 🎉**
