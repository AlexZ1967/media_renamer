#!/bin/bash

################################################################################
#                                                                              #
#  🚀 УСТАНОВЩИК: Media Renamer with Qwen2.5-VL (Linux/macOS)               #
#                                                                              #
#  Этот скрипт автоматически:                                                #
#  • Проверяет зависимости (Python 3.8+, Git)                               #
#  • Создает виртуальное окружение (venv)                                    #
#  • Устанавливает все Python пакеты                                         #
#  • Загружает модель Qwen2.5-VL (если нужно)                               #
#  • Запускает финальную проверку                                            #
#                                                                              #
################################################################################

set -e  # Выход при ошибке

# Цвета для вывода
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Функции для вывода
print_header() {
    echo -e "\n${BLUE}══════════════════════════════════════════════════════════${NC}"
    echo -e "${BLUE}  $1${NC}"
    echo -e "${BLUE}══════════════════════════════════════════════════════════${NC}\n"
}

print_success() {
    echo -e "${GREEN}✅ $1${NC}"
}

print_error() {
    echo -e "${RED}❌ $1${NC}"
}

print_warning() {
    echo -e "${YELLOW}⚠️  $1${NC}"
}

print_info() {
    echo -e "${BLUE}ℹ️  $1${NC}"
}

# Проверка ОС
check_os() {
    print_header "ПРОВЕРКА ОПЕРАЦИОННОЙ СИСТЕМЫ"
    
    if [[ "$OSTYPE" == "linux-gnu"* ]]; then
        OS="Linux"
        print_success "Операционная система: Linux"
    elif [[ "$OSTYPE" == "darwin"* ]]; then
        OS="macOS"
        print_success "Операционная система: macOS"
    else
        print_error "Неподдерживаемая ОС: $OSTYPE"
        exit 1
    fi
}

# Проверка Python
check_python() {
    print_header "ПРОВЕРКА PYTHON"
    
    if ! command -v python3 &> /dev/null; then
        print_error "Python 3 не найден"
        print_info "Linux: sudo apt-get install python3 python3-venv python3-dev"
        print_info "macOS: brew install python3"
        exit 1
    fi
    
    PYTHON_VERSION=$(python3 --version | cut -d' ' -f2)
    PYTHON_MAJOR=$(echo $PYTHON_VERSION | cut -d'.' -f1)
    PYTHON_MINOR=$(echo $PYTHON_VERSION | cut -d'.' -f2)
    
    print_success "Python версия: $PYTHON_VERSION"
    
    if [[ $PYTHON_MAJOR -lt 3 ]] || [[ $PYTHON_MINOR -lt 8 ]]; then
        print_error "Требуется Python 3.8 или выше"
        exit 1
    fi
}

# Проверка Git
check_git() {
    print_header "ПРОВЕРКА GIT"
    
    if ! command -v git &> /dev/null; then
        print_warning "Git не найден (опционально)"
        print_info "Linux: sudo apt-get install git"
        print_info "macOS: brew install git"
    else
        GIT_VERSION=$(git --version | cut -d' ' -f3)
        print_success "Git версия: $GIT_VERSION"
    fi
}

# Проверка pip
check_pip() {
    print_header "ПРОВЕРКА PIP"
    
    if ! python3 -m pip --version &> /dev/null; then
        print_error "pip не найден"
        print_info "Установка pip..."
        python3 -m ensurepip --default-pip
    fi
    
    PIP_VERSION=$(python3 -m pip --version | cut -d' ' -f2)
    print_success "pip версия: $PIP_VERSION"
}

# Создание venv
create_venv() {
    print_header "СОЗДАНИЕ ВИРТУАЛЬНОГО ОКРУЖЕНИЯ"
    
    VENV_DIR="venv"
    
    if [ -d "$VENV_DIR" ]; then
        print_warning "Директория $VENV_DIR уже существует"
        read -p "Перезаписать? (y/n) " -n 1 -r
        echo
        if [[ $REPLY =~ ^[Yy]$ ]]; then
            rm -rf "$VENV_DIR"
            print_info "Удалена старая версия"
        else
            print_info "Используется существующее окружение"
            return
        fi
    fi
    
    print_info "Создание venv в $VENV_DIR..."
    python3 -m venv "$VENV_DIR"
    print_success "venv создан"
}

# Активация venv
activate_venv() {
    print_info "Активация venv..."
    source "$VENV_DIR/bin/activate"
    print_success "venv активирован"
}

# Обновление pip
upgrade_pip() {
    print_header "ОБНОВЛЕНИЕ PIP"
    
    print_info "Обновление pip, setuptools, wheel..."
    python3 -m pip install --upgrade pip setuptools wheel > /dev/null 2>&1
    print_success "pip обновлен"
}

# Установка зависимостей
install_requirements() {
    print_header "УСТАНОВКА ЗАВИСИМОСТЕЙ"
    
    if [ ! -f "requirements.txt" ]; then
        print_error "requirements.txt не найден"
        exit 1
    fi
    
    print_info "Установка пакетов из requirements.txt..."
    print_info "Это может занять несколько минут..."
    
    # Показываем прогресс
    python3 -m pip install -r requirements.txt
    
    print_success "Все зависимости установлены"
}

# Проверка GPU (опционально)
check_gpu() {
    print_header "ПРОВЕРКА GPU (ОПЦИОНАЛЬНО)"
    
    print_info "Проверка CUDA..."
    
    if python3 -c "import torch; print(f'CUDA доступен: {torch.cuda.is_available()}')" 2>/dev/null; then
        if python3 -c "import torch; exit(0 if torch.cuda.is_available() else 1)"; then
            CUDA_VERSION=$(python3 -c "import torch; print(torch.version.cuda)")
            GPU_NAME=$(python3 -c "import torch; print(torch.cuda.get_device_name(0))")
            GPU_MEMORY=$(python3 -c "import torch; print(torch.cuda.get_device_properties(0).total_memory / 1024**3)")
            
            print_success "GPU найден!"
            print_info "CUDA версия: $CUDA_VERSION"
            print_info "GPU: $GPU_NAME"
            print_info "Память: ${GPU_MEMORY:.1f} GB"
        else
            print_warning "CUDA не доступен (будет использоваться CPU, это медленнее)"
        fi
    else
        print_warning "PyTorch не установлен или есть проблемы с CUDA"
    fi
}

# Финальная проверка
final_verification() {
    print_header "ФИНАЛЬНАЯ ПРОВЕРКА"
    
    if [ -f "verify_integration.py" ]; then
        print_info "Запуск скрипта проверки..."
        python3 verify_integration.py
    else
        print_warning "verify_integration.py не найден"
    fi
}

# Инструкции по использованию
print_instructions() {
    print_header "УСТАНОВКА ЗАВЕРШЕНА! 🎉"
    
    echo -e "${GREEN}Система готова к использованию!${NC}\n"
    
    echo "📝 Следующие шаги:\n"
    
    echo "1️⃣  Активировать окружение (если еще не активировано):"
    echo -e "   ${BLUE}source venv/bin/activate${NC}\n"
    
    echo "2️⃣  (Опционально) Запустить тесты:"
    echo -e "   ${BLUE}python test_florence2_model.py${NC}   # smoke-тест Florence"
    echo -e "   ${BLUE}python test_qwen_full_pipeline.py${NC}   # если используете Qwen\n"
    
    echo "3️⃣  Проверить систему:"
    echo -e "   ${BLUE}python verify_integration.py${NC} (опционально)\n"
    
    echo "4️⃣  Использовать программу:"
    echo -e "   ${BLUE}python main.py --source ./media --dry-run --max-filename-length 50 --name-language en${NC}\n"
    
    echo "📚 Документация:"
    echo -e "   ${BLUE}QUICK_START_QWEN.md${NC} - быстрый старт"
    echo -e "   ${BLUE}QWEN_INTEGRATION_COMPLETE.md${NC} - полная документация"
    echo -e "   ${BLUE}README.md${NC} - основная информация\n"
}

# Главная функция
main() {
    clear
    
    echo -e "${BLUE}"
    echo "╔════════════════════════════════════════════════════════════╗"
    echo "║                                                            ║"
    echo "║   🚀 УСТАНОВКА: Media Renamer with Qwen2.5-VL            ║"
    echo "║                                                            ║"
    echo "╚════════════════════════════════════════════════════════════╝"
    echo -e "${NC}"
    
    # Проверки
    check_os
    check_python
    check_git
    check_pip
    
    # Установка
    create_venv
    activate_venv
    upgrade_pip
    install_requirements
    check_gpu
    
    # Финальная проверка (опционально)
    read -p "Запустить финальную проверку? (y/n) " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        final_verification
    fi
    
    # Инструкции
    print_instructions
    
    echo -e "${GREEN}✅ Установка успешно завершена!${NC}\n"
}

# Запуск
main "$@"
