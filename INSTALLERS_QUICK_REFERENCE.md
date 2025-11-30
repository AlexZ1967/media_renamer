# 🚀 ПОРТАБЕЛЬНЫЕ УСТАНОВЩИКИ - БЫСТРАЯ СПРАВКА

## 🎯 ТРИ ВАРИАНТА УСТАНОВКИ

### 1. САМЫЙ ПРОСТОЙ (для всех)
```bash
python setup.py
```
✅ Автоматически определит вашу ОС и запустит нужный установщик

---

### 2. СПЕЦИФИЧНЫЙ ДЛЯ ВАШЕЙ ОС

**Linux / macOS:**
```bash
chmod +x install.sh
./install.sh
```

**Windows:**
```cmd
install.bat
```

---

### 3. ЕСЛИ ЧТО-ТО НЕ РАБОТАЕТ
```bash
python install_portable.py
```
✅ Универсальный Python установщик, работает везде

---

## 📋 ВСЕ УСТАНОВЩИКИ

| Файл | Размер | Платформа | Для кого |
|------|--------|-----------|----------|
| `setup.py` | 7.7 KB | Все | 👶 Новичок |
| `install.sh` | 9.7 KB | Linux/macOS | 🖥️ Опытный (Unix) |
| `install.bat` | 8.0 KB | Windows | 💻 Опытный (Windows) |
| `install_portable.py` | 17 KB | Все | 🛠️ Резервный вариант |

---

## ✅ ЧТО ПРОИСХОДИТ ПРИ УСТАНОВКЕ

1. ✓ Проверка Python 3.8+
2. ✓ Создание venv
3. ✓ Установка зависимостей
4. ✓ Проверка GPU/CUDA
5. ✓ Финальная проверка (7/7 тестов)

**Время:** 5-10 минут

---

## 🎓 ПО ВАШЕМУ УРОВНЮ

**Я новичок:**
```bash
python setup.py
```

**Я опытный пользователь Linux/macOS:**
```bash
./install.sh
```

**Я пользователь Windows:**
```bash
install.bat
```

**У меня проблемы:**
```bash
python install_portable.py
```

---

## 📚 ПОЛНАЯ ДОКУМЕНТАЦИЯ

- `INSTALLATION_QUICK.md` - 2 минуты
- `PORTABLE_INSTALLATION.md` - 10 минут
- `PORTABLE_INSTALLERS_FULL.md` - 15 минут

---

## 🆘 ЕСЛИ ЧТО-ТО НЕ РАБОТАЕТ

```bash
# Проверить систему
python verify_integration.py

# Диагностика
python test_qwen_load_diagnostic.py

# Справка
python main.py --help
```

---

## 🎯 НАЧНИТЕ СЕЙЧАС

```bash
python setup.py
```

**Готово! 🎉**
