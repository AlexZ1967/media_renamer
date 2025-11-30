"""
Smoke-тест описания одного видео из test_media для Florence (CPU) и Qwen (GPU).

Тесты пропускаются по умолчанию. Для запуска установите переменные окружения:
  RUN_FLORENCE_VIDEO=1  # Florence на CPU
  RUN_QWEN_VIDEO=1      # Qwen2.5-VL на GPU (требуется CUDA)
"""

import os
from collections import Counter
from pathlib import Path
import unittest
import torch

from config import AVAILABLE_MODELS
from florence_model import FlorenceModel
from media_processor import MediaProcessor
from open_models import QwenVLModel


class BaseVideoTest(unittest.TestCase):
    """Общий функционал поиска видео и извлечения кадров."""

    def setUp(self):
        self.test_media_dir = Path("test_media")
        videos = sorted(self.test_media_dir.glob("*.mp4"))
        if not videos:
            self.skipTest("В test_media нет mp4 файлов")
        self.video_path = videos[0]

    def extract_descriptions(self, model):
        frames = MediaProcessor.get_video_frames(self.video_path)
        self.assertGreater(len(frames), 0, "Не удалось извлечь кадры из видео")

        model.initialize()
        descriptions = [
            model.describe_image(frame) for frame in frames if frame is not None
        ]
        descriptions = [d for d in descriptions if d and d != "unknown"]
        self.assertGreater(len(descriptions), 0, "Модель не вернула описания кадров")
        top_description = Counter(descriptions).most_common(1)[0][0]

        print(f"Видео: {self.video_path.name}")
        print(f"Кадров: {len(frames)}")
        print("Описания кадров:", descriptions)
        print("Итоговое описание:", top_description)
        return top_description


@unittest.skipUnless(
    os.environ.get("RUN_FLORENCE_VIDEO") == "1",
    "Пропуск: установите RUN_FLORENCE_VIDEO=1 для запуска smoke-теста Florence",
)
class FlorenceVideoDescriptionTest(BaseVideoTest):
    """Smoke-тест описания первого mp4 из test_media Florence на CPU."""

    def setUp(self):
        super().setUp()
        self.model = FlorenceModel(device="cpu")

    def tearDown(self):
        try:
            self.model.unload()
        except Exception:
            pass

    def test_describe_first_video_florence(self):
        top_description = self.extract_descriptions(self.model)
        self.assertIsInstance(top_description, str)
        self.assertNotEqual(top_description, "unknown")


@unittest.skipUnless(
    os.environ.get("RUN_QWEN_VIDEO") == "1",
    "Пропуск: установите RUN_QWEN_VIDEO=1 для запуска smoke-теста Qwen",
)
class QwenVideoDescriptionTest(BaseVideoTest):
    """Smoke-тест описания первого mp4 из test_media Qwen2.5-VL на GPU."""

    def setUp(self):
        super().setUp()
        if not torch.cuda.is_available():
            self.skipTest("CUDA недоступна")
        model_id = AVAILABLE_MODELS["qwen2.5-vl"]["id"]
        self.model = QwenVLModel(model_name=model_id, device="cuda")

    def tearDown(self):
        try:
            self.model.unload()
        except Exception:
            pass

    def test_describe_first_video_qwen(self):
        top_description = self.extract_descriptions(self.model)
        self.assertIsInstance(top_description, str)
        self.assertNotEqual(top_description, "unknown")


if __name__ == "__main__":
    unittest.main()
