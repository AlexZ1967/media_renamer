#!/usr/bin/env python3
"""
Media File Renamer - Переименование файлов медиа с помощью Florence

Использование:
    python main.py --source /path/to/media --max-workers 4 --dry-run
"""

import argparse
import logging
from collections import Counter
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed
from threading import Lock
from tqdm import tqdm

from config import (
    MAX_WORKERS,
    LOG_FILE,
    MEDIA_EXTENSIONS,
    AVAILABLE_MODELS,
    GOOGLE_API_KEY,
    MISTRAL_API_KEY,
    VIDEO_FRAME_INTERVAL_SECONDS,
    VIDEO_MAX_FRAMES,
    NAME_LANGUAGE,
)
from logger import OperationLogger, setup_logging
from florence_model import FlorenceModel
from api_models import GeminiAPIModel, MistralPixtralAPIModel
from open_models import LLaVAModel, QwenVLModel, InternVLModel, MobileVLMModel
from media_processor import MediaProcessor
from renamer import FileRenamer

logger = logging.getLogger(__name__)


class MediaFileRenamer:
    """Главный класс для переименования файлов"""
    
    def __init__(self, dry_run: bool = False, max_workers: int = MAX_WORKERS, model_name: str = None, device: str = 'cuda', name_language: str = 'en'):  # type: ignore
        self.dry_run = dry_run
        self.max_workers = max_workers
        self.model_name = model_name or 'florence-base'
        self.device = device
        self.name_language = name_language or 'en'
        
        # Инициализируем нужную модель в зависимости от типа
        model_info = AVAILABLE_MODELS[self.model_name]
        
        if model_info['type'] == 'local':
            model_id = model_info['id']
            
            # Florence модели
            if self.model_name.startswith('florence'):
                self.model = FlorenceModel(model_id=model_id, device=self.device, language=self.name_language)
            
            # LLaVA модели
            elif self.model_name == 'llava-1.5' or self.model_name == 'llava-next':
                self.model = LLaVAModel(model_name=model_id, device=self.device, language=self.name_language)
            
            # Qwen-VL модель
            elif self.model_name == 'qwen-vl':
                self.model = QwenVLModel(model_name=model_id, device=self.device, language=self.name_language)
            
            # Qwen2.5-VL модель
            elif self.model_name == 'qwen2.5-vl':
                self.model = QwenVLModel(model_name=model_id, device=self.device, language=self.name_language)
            
            # InternVL модель
            elif self.model_name == 'internvl':
                self.model = InternVLModel(model_name=model_id, device=self.device, language=self.name_language)
            
            # MobileVLM модель
            elif self.model_name == 'mobilevlm':
                self.model = MobileVLMModel(model_name=model_id, device=self.device, language=self.name_language)
            
            # BLIP-2 модель (используем Florence как fallback)
            else:
                self.model = FlorenceModel(model_id=model_id, device=self.device, language=self.name_language)
        
        elif model_info['type'] == 'api':
            if model_info['provider'] == 'google':
                # Google Gemini API
                self.model = GeminiAPIModel(api_key=GOOGLE_API_KEY)
            elif model_info['provider'] == 'mistral':
                # Mistral Pixtral API
                self.model = MistralPixtralAPIModel(api_key=MISTRAL_API_KEY)
        
        self.operation_logger = OperationLogger(LOG_FILE)
        # Lock для потокобезопасности при работе с моделью
        self.model_lock = Lock()

    def _transliterate_ru(self, text: str) -> str:
        """Простая транслитерация русского текста в латиницу"""
        mapping = {
            'а':'a','б':'b','в':'v','г':'g','д':'d','е':'e','ё':'e','ж':'zh','з':'z','и':'i','й':'y',
            'к':'k','л':'l','м':'m','н':'n','о':'o','п':'p','р':'r','с':'s','т':'t','у':'u','ф':'f',
            'х':'h','ц':'ts','ч':'ch','ш':'sh','щ':'sch','ъ':'','ы':'y','ь':'','э':'e','ю':'yu','я':'ya'
        }
        result = []
        for ch in text:
            lower = ch.lower()
            if lower in mapping:
                rep = mapping[lower]
                if ch.isupper():
                    rep = rep.capitalize()
                result.append(rep)
            else:
                result.append(ch)
        return ''.join(result)
    
    def _apply_language_postprocessing(self, description: str) -> str:
        if not description:
            return description
        if self.name_language == 'ru-translit':
            return self._transliterate_ru(description)
        return description
    
    def process_media_file(self, file_path: Path) -> bool:
        """
        Обрабатывает один медиа файл
        
        Args:
            file_path: Путь к файлу
            
        Returns:
            True если обработка прошла успешно
        """
        try:
            description = None
            file_type = None
            
            # Определяем тип файла и описываем его
            if MediaProcessor.is_image(file_path):
                file_type = "image"
                image = MediaProcessor.load_image(file_path)
                if image:
                    # Используем Lock для потокобезопасного доступа к модели
                    with self.model_lock:
                        description = self.model.describe_image(image)
            
            elif MediaProcessor.is_video(file_path):
                file_type = "video"
                frames = MediaProcessor.get_video_frames(
                    file_path,
                    interval_seconds=VIDEO_FRAME_INTERVAL_SECONDS,
                    max_frames=VIDEO_MAX_FRAMES
                )
                descriptions = []
                for frame in frames:
                    with self.model_lock:
                        desc = self.model.describe_image(frame)
                        if desc and desc != "unknown":
                            descriptions.append(desc)
                if descriptions:
                    # Берём самое частое осмысленное описание
                    description = Counter(descriptions).most_common(1)[0][0]

            # Постобработка описания с учетом языка
            description = self._apply_language_postprocessing(description)
            
            if not description or not file_type:
                self.operation_logger.log_operation(
                    old_name=file_path.name,
                    new_name=file_path.name,
                    description="failed_to_describe",
                    file_type=file_type or "unknown",
                    success=False,
                    error_message="Не удалось получить описание"
                )
                return False
            
            # Создаем новое имя файла
            new_path = FileRenamer.create_new_filename(file_path, description)
            
            # Проверяем валидность переименования
            if not FileRenamer.is_valid_rename(file_path, new_path):
                if file_path.name == new_path.name:
                    logger.info(f"Имя уже совпадает, переименование не требуется: {file_path.name}")
                else:
                    logger.warning(f"Пропуск файла с некорректным переименованием: {file_path.name}")
                return False
            
            # Переименовываем файл
            success, error = FileRenamer.rename_file(file_path, new_path, self.dry_run)
            
            self.operation_logger.log_operation(
                old_name=file_path.name,
                new_name=new_path.name,
                description=description,
                file_type=file_type,
                success=success,
                error_message=error or None  # type: ignore
            )
            
            return success
        
        except Exception as e:
            logger.error(f"Ошибка при обработке {file_path}: {e}")
            self.operation_logger.log_operation(
                old_name=file_path.name,
                new_name=file_path.name,
                description="error",
                file_type="unknown",
                success=False,
                error_message=str(e)
            )
            return False
    
    def process_directory(self, source_dir: Path):
        """
        Обрабатывает все медиа файлы в директории или один файл
        
        Args:
            source_dir: Путь к директории или файлу
        """
        if source_dir.is_file():
            media_files = [source_dir]
        elif source_dir.is_dir():
            media_files = [
                f for f in source_dir.rglob('*')
                if f.is_file() and f.suffix.lower() in MEDIA_EXTENSIONS
            ]
        else:
            logger.error(f"Путь не найден: {source_dir}")
            return
        
        if not media_files:
            logger.warning(f"Не найдено медиа файлов по пути: {source_dir}")
            return
        
        logger.info(f"Найдено {len(media_files)} медиа файлов для обработки")
        
        if self.dry_run:
            logger.info("=== РЕЖИМ ИМИТАЦИИ (dry-run) - файлы не будут переименованы ===")
        
        # Инициализируем модель в главном потоке, чтобы избежать проблем многопоточности
        with self.model_lock:
            self.model.initialize()
        
        # Обрабатываем файлы с использованием потоков
        with ThreadPoolExecutor(max_workers=self.max_workers) as executor:
            # Подготавливаем задачи
            future_to_file = {
                executor.submit(self.process_media_file, file_path): file_path
                for file_path in media_files
            }
            
            # Обрабатываем результаты с прогресс-баром
            with tqdm(total=len(media_files), desc="Обработка файлов") as pbar:
                for future in as_completed(future_to_file):
                    pbar.update(1)
        
        # Выгружаем модель
        with self.model_lock:
            self.model.unload()
        
        # Выводим сводку
        self._print_summary()
    
    def _print_summary(self):
        """Выводит сводку операций"""
        summary = self.operation_logger.get_summary()
        
        logger.info("=" * 50)
        logger.info("СВОДКА ОПЕРАЦИЙ")
        logger.info("=" * 50)
        logger.info(f"Всего файлов: {summary['total']}")
        logger.info(f"Успешно переименовано: {summary['successful']}")
        logger.info(f"Ошибок: {summary['failed']}")
        logger.info(f"Процент успеха: {summary['success_rate']:.1f}%")
        if summary.get("new_name_lengths"):
            avg_len = sum(summary["new_name_lengths"]) / len(summary["new_name_lengths"])
            max_len = max(summary["new_name_lengths"])
            logger.info(f"Средняя длина нового имени: {avg_len:.1f}")
            logger.info(f"Максимальная длина нового имени: {max_len}")
        logger.info(f"Лог сохранен в: {self.operation_logger.log_file}")
        logger.info("=" * 50)


def print_available_models():
    """Выводит список доступных моделей"""
    print("\n" + "=" * 90)
    print("ДОСТУПНЫЕ МОДЕЛИ ДЛЯ ОПИСАНИЯ ИЗОБРАЖЕНИЙ")
    print("=" * 90 + "\n")
    
    print("📚 ЛОКАЛЬНЫЕ МОДЕЛИ (работают без интернета):\n")
    for key, model in AVAILABLE_MODELS.items():
        if model['type'] == 'local':
            print(f"  📌 {key}")
            print(f"     ID: {model['id']}")
            print(f"     {model['description']}")
            print(f"     Размер: {model['size']}, Производительность: {model['performance']}\n")
    
    print("\n🌐 ОБЛАЧНЫЕ API МОДЕЛИ (требуют API ключ):\n")
    for key, model in AVAILABLE_MODELS.items():
        if model['type'] == 'api':
            print(f"  🔌 {key}")
            print(f"     ID: {model['id']}")
            print(f"     {model['description']}")
            print(f"     Производительность: {model['performance']}")
            print(f"     Переменная окружения: {model['provider'].upper()}_API_KEY\n")
    
    print("\nПРИМЕРЫ ИСПОЛЬЗОВАНИЯ:")
    print("  # Локальная модель (по умолчанию)")
    print("  python main.py --source ./media --dry-run")
    print()
    print("  # Использовать большую модель Florence")
    print("  python main.py --source ./media --model florence-large --dry-run")
    print()
    print("  # Использовать Google Gemini API")
    print("  export GOOGLE_API_KEY='your-api-key'")
    print("  python main.py --source ./media --model gemini --dry-run")
    print()
    print("  # Использовать Mistral Pixtral API")
    print("  export MISTRAL_API_KEY='your-api-key'")
    print("  python main.py --source ./media --model mistral-pixtral --dry-run")
    print("\n" + "=" * 90 + "\n")


def main():
    """Главная функция"""
    parser = argparse.ArgumentParser(
        description="Переименование медиа файлов с использованием различных моделей AI"
    )
    
    parser.add_argument(
        '--source', '-s',
        type=Path,
        required=False,
        help='Путь к директории с медиа файлами или к одному файлу'
    )
    
    parser.add_argument(
        '--model', '-m',
        type=str,
        default='florence-base',
        choices=list(AVAILABLE_MODELS.keys()),
        help=f'Выбор модели для описания (по умолчанию: florence-base)'
    )
    
    parser.add_argument(
        '--list-models',
        action='store_true',
        help='Показать список доступных моделей и выход'
    )
    
    parser.add_argument(
        '--max-workers', '-w',
        type=int,
        default=MAX_WORKERS,
        help=f'Количество потоков для обработки (по умолчанию: {MAX_WORKERS})'
    )
    
    parser.add_argument(
        '--dry-run',
        action='store_true',
        help='Режим имитации без переименования файлов'
    )
    
    parser.add_argument(
        '--output-log', '-l',
        type=Path,
        default=LOG_FILE,
        help=f'Путь к файлу логов (по умолчанию: {LOG_FILE})'
    )
    
    parser.add_argument(
        '--device',
        choices=['cuda', 'cpu'],
        default='cuda',
        help='Устройство для обработки (cuda или cpu)'
    )
    
    parser.add_argument(
        '--max-filename-length',
        type=int,
        default=None,
        help='Максимальная длина итогового имени файла (перекрывает значение из config.py)'
    )
    
    parser.add_argument(
        '--filename-length-buffer',
        type=int,
        default=None,
        help='Дополнительный запас символов перед жестким усечением имени файла'
    )
    
    parser.add_argument(
        '--name-language',
        choices=['en', 'ru', 'ru-translit'],
        default=NAME_LANGUAGE,
        help='Язык описания для имени файла (en, ru, ru-translit)'
    )
    
    args = parser.parse_args()
    
    # Если запрошен список моделей, выводим его и выходим
    if args.list_models:
        print_available_models()
        return
    
    # Проверяем, что --source указан при обработке файлов
    if args.source is None:
        parser.error("--source является обязательным при обработке файлов (используйте --list-models для показа доступных моделей)")
    
    # Проверяем API ключ для облачных моделей
    model_info = AVAILABLE_MODELS[args.model]
    if model_info['requires_api']:
        if model_info['provider'] == 'google' and not GOOGLE_API_KEY:
            parser.error(f"Для модели {args.model} требуется API ключ Google. Установите переменную GOOGLE_API_KEY")
        elif model_info['provider'] == 'mistral' and not MISTRAL_API_KEY:
            parser.error(f"Для модели {args.model} требуется API ключ Mistral. Установите переменную MISTRAL_API_KEY")
    
    # Инициализируем логирование
    setup_logging(logging.INFO)
    
    # Переопределяем максимальную длину имени при необходимости
    if args.max_filename_length:
        from config import MAX_FILENAME_LENGTH as CFG_MAX_FILENAME_LENGTH
        if args.max_filename_length > 0:
            # Обновляем глобальный лимит в renamer через monkeypatch
            import renamer  # type: ignore
            renamer.MAX_FILENAME_LENGTH = args.max_filename_length
            renamer.FileRenamer.sanitize_filename.__defaults__ = (
                args.max_filename_length,
                renamer.MAX_FILENAME_BUFFER,
            )
            renamer.FileRenamer.create_new_filename.__defaults__ = (args.max_filename_length,)
            logger.info(f"Макс. длина имени файла переопределена: {args.max_filename_length} (cfg: {CFG_MAX_FILENAME_LENGTH})")
        else:
            logger.warning("Игнорирую некорректное значение --max-filename-length (должно быть >0)")
    
    if args.filename_length_buffer is not None:
        from config import MAX_FILENAME_BUFFER as CFG_BUFFER
        import renamer  # type: ignore
        buffer_val = max(0, args.filename_length_buffer)
        renamer.MAX_FILENAME_BUFFER = buffer_val
        # sanitize_filename defaults: (max_length, buffer)
        current_max = renamer.FileRenamer.sanitize_filename.__defaults__[0]
        renamer.FileRenamer.sanitize_filename.__defaults__ = (current_max, buffer_val)
        logger.info(f"Запас длины имени файла установлен: {buffer_val} (cfg: {CFG_BUFFER})")
    
    name_language = args.name_language
    # Florence модели корректно работают только с английским описанием,
    # поэтому при выборе русских режимов принудительно переключаемся на en.
    if args.model.startswith("florence") and name_language.startswith("ru"):
        logger.warning(
            f"Модель {args.model} не поддерживает русские промпты, переключаю язык имен на en"
        )
        name_language = "en"
    
    logger.info("Media File Renamer - Инициализация")
    logger.info(f"Исходная директория: {args.source}")
    logger.info(f"Выбранная модель: {args.model}")
    logger.info(f"  ID модели: {AVAILABLE_MODELS[args.model]['id']}")
    logger.info(f"  Тип: {AVAILABLE_MODELS[args.model]['type']}")
    logger.info(f"Максимум потоков: {args.max_workers}")
    logger.info(f"Устройство обработки: {args.device}")
    
    # Создаем переименователь и обрабатываем файлы
    renamer = MediaFileRenamer(
        dry_run=args.dry_run,
        max_workers=args.max_workers,
        model_name=args.model,
        device=args.device,
        name_language=name_language,
    )
    
    renamer.process_directory(args.source)


if __name__ == '__main__':
    main()
