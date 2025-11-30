"""
Тесты для модулей переименования
"""

import unittest
from pathlib import Path
import tempfile
from renamer import FileRenamer


class TestFileRenamer(unittest.TestCase):
    """Тесты для класса FileRenamer"""
    
    def test_sanitize_filename_basic(self):
        """Тест базовой санитизации"""
        result = FileRenamer.sanitize_filename("hello world")
        self.assertEqual(result, "hello_world")
    
    def test_sanitize_filename_special_chars(self):
        """Тест удаления специальных символов"""
        result = FileRenamer.sanitize_filename("hello<world>test")
        self.assertEqual(result, "helloworldtest")
    
    def test_sanitize_filename_multiple_spaces(self):
        """Тест замены множественных пробелов"""
        result = FileRenamer.sanitize_filename("hello   world")
        self.assertEqual(result, "hello_world")
    
    def test_sanitize_filename_max_length(self):
        """Тест ограничения максимальной длины"""
        long_text = "a" * 200
        result = FileRenamer.sanitize_filename(long_text, max_length=50)
        self.assertLessEqual(len(result), 50)
    
    def test_sanitize_filename_empty(self):
        """Тест обработки пустой строки"""
        result = FileRenamer.sanitize_filename("!!!###")
        self.assertEqual(result, "file")
    
    def test_create_new_filename(self):
        """Тест создания нового имени файла"""
        original = Path("/path/to/image.jpg")
        description = "beautiful sunset"
        new_path = FileRenamer.create_new_filename(original, description)
        
        self.assertEqual(new_path.parent, original.parent)
        self.assertTrue(new_path.name.endswith(".jpg"))
        self.assertIn("sunset", new_path.name.lower())
    
    def test_is_valid_rename_same_directory(self):
        """Тест проверки валидности переименования"""
        original = Path("/path/to/image.jpg")
        new_path = Path("/path/to/new_image.jpg")
        
        self.assertTrue(FileRenamer.is_valid_rename(original, new_path))
    
    def test_is_valid_rename_different_extension(self):
        """Тест проверки невалидности при разных расширениях"""
        original = Path("/path/to/image.jpg")
        new_path = Path("/path/to/image.png")
        
        self.assertFalse(FileRenamer.is_valid_rename(original, new_path))
    
    def test_is_valid_rename_different_directory(self):
        """Тест проверки невалидности при разных директориях"""
        original = Path("/path/to/image.jpg")
        new_path = Path("/different/path/image.jpg")
        
        self.assertFalse(FileRenamer.is_valid_rename(original, new_path))
    
    def test_is_valid_rename_same_name(self):
        """Тест проверки невалидности при одинаковых именах"""
        original = Path("/path/to/image.jpg")
        new_path = Path("/path/to/image.jpg")
        
        self.assertFalse(FileRenamer.is_valid_rename(original, new_path))


class TestRenameFileOperation(unittest.TestCase):
    """Тесты для операции переименования файла"""
    
    def setUp(self):
        """Создание временной директории для тестов"""
        self.temp_dir = tempfile.TemporaryDirectory()
        self.temp_path = Path(self.temp_dir.name)
    
    def tearDown(self):
        """Очистка временной директории"""
        self.temp_dir.cleanup()
    
    def test_rename_file_dry_run(self):
        """Тест сухого прогона переименования"""
        # Создаем тестовый файл
        test_file = self.temp_path / "test.jpg"
        test_file.write_text("test content")
        
        new_path = self.temp_path / "renamed.jpg"
        success, error = FileRenamer.rename_file(test_file, new_path, dry_run=True)
        
        self.assertTrue(success)
        self.assertIsNone(error)
        # Файл не должен быть переименован в режиме dry-run
        self.assertTrue(test_file.exists())
        self.assertFalse(new_path.exists())
    
    def test_rename_file_actual(self):
        """Тест реального переименования"""
        # Создаем тестовый файл
        test_file = self.temp_path / "test.jpg"
        test_file.write_text("test content")
        
        new_path = self.temp_path / "renamed.jpg"
        success, error = FileRenamer.rename_file(test_file, new_path, dry_run=False)
        
        self.assertTrue(success)
        self.assertIsNone(error)
        # Файл должен быть переименован
        self.assertFalse(test_file.exists())
        self.assertTrue(new_path.exists())
    
    def test_rename_nonexistent_file(self):
        """Тест переименования несуществующего файла"""
        nonexistent = self.temp_path / "nonexistent.jpg"
        new_path = self.temp_path / "renamed.jpg"
        
        success, error = FileRenamer.rename_file(nonexistent, new_path)
        
        self.assertFalse(success)
        self.assertIsNotNone(error)


if __name__ == '__main__':
    unittest.main()
