"""
Smoke-тест на синтетическом изображении с простыми фигурами:
красный квадрат и белый круг на чёрном фоне.

Тест пропускается по умолчанию, чтобы не тянуть модель.
Установите RUN_FLORENCE_TEST=1 для запуска.
"""

import os
import unittest
import torch
from PIL import Image, ImageDraw

from florence_model import FlorenceModel


def make_test_image(size=(256, 256)):
    """Создаёт изображение с красным квадратом и белым кругом на чёрном фоне."""
    img = Image.new("RGB", size, "black")
    draw = ImageDraw.Draw(img)
    # Красный квадрат слева
    draw.rectangle([40, 40, 140, 140], fill="red")
    # Белый круг справа
    draw.ellipse([150, 70, 230, 150], fill="white")
    return img


@unittest.skipUnless(
    os.environ.get("RUN_FLORENCE_TEST") == "1",
    "Пропуск: установите RUN_FLORENCE_TEST=1 для запуска smoke-теста"
)
class FlorenceShapesTest(unittest.TestCase):
    """Проверка описания синтетического изображения."""

    def setUp(self):
        if not torch.cuda.is_available():
            self.skipTest("CUDA недоступна")
        # Используем GPU по требованию
        self.model = FlorenceModel(device="cuda")

    def tearDown(self):
        try:
            self.model.unload()
        except Exception:
            pass

    def test_describe_shapes_image(self):
        img = make_test_image()
        desc = self.model.describe_image(img)
        print(f"Описание: {desc}")

        self.assertIsInstance(desc, str)
        self.assertNotEqual(desc, "unknown")
        self.assertGreater(len(desc.strip()), 0)


if __name__ == "__main__":
    unittest.main()
