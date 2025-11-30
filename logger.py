"""
Логирование операций переименования
"""

import json
import logging
from pathlib import Path
from datetime import datetime
from typing import List, Dict, Any
from config import MAX_FILENAME_LENGTH

logger = logging.getLogger(__name__)


class OperationLogger:
    """Логирование операций переименования"""
    
    def __init__(self, log_file: Path):
        self.log_file = log_file
        self.operations: List[Dict[str, Any]] = []
        # Операции текущего запуска (для сводки)
        self.session_operations: List[Dict[str, Any]] = []
        self._load_existing_log()
    
    def _load_existing_log(self):
        """Загружает существующий лог, если он есть"""
        if self.log_file.exists():
            try:
                with open(self.log_file, 'r', encoding='utf-8') as f:
                    self.operations = json.load(f)
            except (json.JSONDecodeError, IOError):
                self.operations = []
    
    def log_operation(
        self,
        old_name: str,
        new_name: str,
        description: str,
        file_type: str,
        success: bool,
        error_message: str = None  # type: ignore
    ):
        """Логирует операцию переименования"""
        operation = {
            "timestamp": datetime.now().isoformat(),
            "old_name": old_name,
            "new_name": new_name,
            "description": description,
            "file_type": file_type,
            "success": success,
            "error": error_message,
            "new_name_length": min(len(new_name), MAX_FILENAME_LENGTH),
        }
        self.operations.append(operation)
        self.session_operations.append(operation)
        self._save_log()
        
        status = "✓" if success else "✗"
        if error_message:
            logger.error(f"{status} {old_name} -> {new_name}: {error_message}")
        else:
            logger.info(f"{status} {old_name} -> {new_name}")
    
    def _save_log(self):
        """Сохраняет лог в файл"""
        try:
            self.log_file.parent.mkdir(parents=True, exist_ok=True)
            with open(self.log_file, 'w', encoding='utf-8') as f:
                json.dump(self.operations, f, ensure_ascii=False, indent=2)
        except IOError as e:
            logger.error(f"Ошибка при сохранении логов: {e}")
    
    def get_summary(self) -> Dict[str, Any]:
        """Возвращает сводку операций за текущую сессию"""
        data = self.session_operations if self.session_operations else self.operations
        successful = sum(1 for op in data if op['success'])
        failed = sum(1 for op in data if not op['success'])
        name_lengths = [op.get("new_name_length", 0) for op in data if op.get("new_name_length") is not None]
        
        return {
            "total": len(data),
            "successful": successful,
            "failed": failed,
            "success_rate": successful / len(data) * 100 if data else 0,
            "new_name_lengths": name_lengths,
        }


def setup_logging(log_level=logging.INFO):
    """Инициализирует логирование"""
    logging.basicConfig(
        level=log_level,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
