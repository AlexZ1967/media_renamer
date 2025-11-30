"""
Логика переименования файлов на основе описаний
"""

import logging
import re
from pathlib import Path
from typing import Tuple, Optional

from config import MAX_FILENAME_LENGTH, MAX_FILENAME_BUFFER

logger = logging.getLogger(__name__)


class FileRenamer:
    """Переименование файлов на основе описаний"""
    
    # Недопустимые символы в имени файла
    INVALID_CHARS = r'[<>:"/\\|?*\x00-\x1f]'
    
    @staticmethod
    def sanitize_filename(
        text: str,
        max_length: int = MAX_FILENAME_LENGTH,
        buffer: int = MAX_FILENAME_BUFFER
    ) -> str:
        """
        Санитизирует текст для использования в имени файла
        
        Args:
            text: Исходный текст
            max_length: Максимальная длина имени файла
            
        Returns:
            Санитизированный текст
        """
        # Удаляем недопустимые символы
        text = re.sub(FileRenamer.INVALID_CHARS, '', text)
        # Убираем знаки препинания и служебные символы, оставляем буквы/цифры/подчёркивание/дефис/пробел
        text = re.sub(r'[^\w\s-]', '', text)
        # Нормализуем пробелы
        text = ' '.join(text.strip().split())
        
        tokens = [t for t in re.split(r'\s+', text) if t]
        parts = []
        current_len = 0
        for token in tokens:
            add_len = len(token) + (1 if parts else 0)  # + underscore between tokens
            if current_len + add_len > max_length:
                break
            parts.append(token)
            current_len += add_len
        
        # Убираем висячие служебные слова в конце, если они остались после усечения
        stop_tail = {"and", "the", "a", "of", "with", "in", "on"}
        while parts and parts[-1].lower() in stop_tail and len(parts) > 1:
            parts.pop()
        
        clean = '_'.join(parts)
        
        # Удаляем повторяющиеся подчеркивания и лишние в начале/конце
        clean = re.sub(r'_+', '_', clean).strip('_')
        
        # Если после усечения мы в пределах мягкого лимита (max_length + buffer), оставляем как есть
        if clean and len(clean) <= max_length + buffer:
            return clean
        
        if not clean:
            clean = "file"
        return clean
    
    @staticmethod
    def create_new_filename(
        original_path: Path,
        description: str,
        max_length: int = MAX_FILENAME_LENGTH
    ) -> Path:
        """
        Создает новое имя файла на основе описания
        
        Args:
            original_path: Исходный путь файла
            description: Описание файла
            max_length: Максимальная длина имени
            
        Returns:
            Path с новым именем файла
        """
        # Сохраняем расширение оригинального файла
        extension = original_path.suffix
        # Длина, доступная под имя без учета расширения
        available = max(1, max_length - len(extension))
        # Санитизируем описание с учетом доступной длины
        clean_description = FileRenamer.sanitize_filename(description, available)
        # Создаем новое имя
        new_filename = f"{clean_description}{extension}"
        
        return original_path.parent / new_filename
    
    @staticmethod
    def rename_file(
        original_path: Path,
        new_path: Path,
        dry_run: bool = False
    ) -> Tuple[bool, Optional[str]]:
        """
        Переименовывает файл
        
        Args:
            original_path: Исходный путь
            new_path: Новый путь
            dry_run: Если True, не выполняет переименование
            
        Returns:
            Кортеж (успех, сообщение об ошибке если есть)
        """
        try:
            if not original_path.exists():
                return False, f"Файл не существует: {original_path}"
            
            if new_path.exists() and new_path != original_path:
                # Генерируем уникальное имя
                counter = 1
                stem = new_path.stem
                suffix = new_path.suffix
                parent = new_path.parent
                
                while new_path.exists():
                    new_path = parent / f"{stem}_{counter}{suffix}"
                    counter += 1
                
                logger.warning(
                    f"Файл {new_path.name} уже существует, "
                    f"используется: {new_path.name}"
                )
            
            if dry_run:
                logger.info(
                    f"[DRY RUN] {original_path.name} → {new_path.name}"
                )
            else:
                original_path.rename(new_path)
                logger.info(f"{original_path.name} → {new_path.name}")
            
            return True, None
        
        except Exception as e:
            error_msg = f"Ошибка при переименовании: {e}"
            logger.error(f"{original_path.name}: {error_msg}")
            return False, error_msg
    
    @staticmethod
    def is_valid_rename(original_path: Path, new_path: Path) -> bool:
        """
        Проверяет, является ли переименование валидным
        
        Args:
            original_path: Исходный путь
            new_path: Новый путь
            
        Returns:
            True если переименование валидно
        """
        # Проверяем, что расширения совпадают
        if original_path.suffix.lower() != new_path.suffix.lower():
            return False
        
        # Проверяем, что родительские директории совпадают
        if original_path.parent != new_path.parent:
            return False
        
        # Проверяем, что имена отличаются
        if original_path.name == new_path.name:
            logger.info(f"Имя уже совпадает, переименование не требуется: {original_path.name}")
            return False
        
        return True
