"""
Простой smoke-тест Florence на одной картинке.

По умолчанию тест пропускается, чтобы не тянуть веса модели без запроса.
Для запуска установите переменную окружения RUN_FLORENCE_TEST=1.
"""

import os
import unittest
from pathlib import Path
from PIL import Image

# Принудительно включаем оффлайн-режим HF, чтобы не дергать сеть и брать из локального кэша
os.environ.setdefault("HF_HUB_OFFLINE", "1")

from florence_model import FlorenceModel


TEST_IMAGE = Path("test_media/gradient.jpg")


@unittest.skipUnless(
    os.environ.get("RUN_FLORENCE_TEST") == "1",
    "Пропуск: установите RUN_FLORENCE_TEST=1 чтобы прогнать smoke-тест Florence"
)
class FlorenceSingleImageTest(unittest.TestCase):
    """Smoke-тест Florence на одной картинке."""

    def setUp(self):
        if not TEST_IMAGE.exists():
            self.skipTest(f"Нет тестового изображения: {TEST_IMAGE}")
        # Используем CPU для совместимости и меньшего потребления памяти
        self.model = FlorenceModel(device="cpu")

    def tearDown(self):
        # Корректно выгружаем модель, если она была создана
        if getattr(self, "model", None):
            try:
                self.model.unload()
            except Exception:
                pass

    def test_describe_single_image(self):
        """Проверяем, что модель возвращает осмысленное описание."""
        image = Image.open(TEST_IMAGE)
        description = self.model.describe_image(image)

        self.assertIsInstance(description, str)
        self.assertGreater(len(description), 0, "Пустое описание")
        self.assertNotEqual(description, "unknown", "Модель не смогла описать изображение")


if __name__ == "__main__":
    unittest.main()
