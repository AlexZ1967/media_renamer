"""
Интеграционный тест обработки одного видеофайла:
- эмулируем несколько кадров;
- модель возвращает описания для кадров;
- итоговое описание выбирается как наиболее частое.
"""

from pathlib import Path
from threading import Lock
from collections import Counter
from PIL import Image

from logger import OperationLogger
from main import MediaFileRenamer
from media_processor import MediaProcessor


class DummyModel:
    """Простая заглушка модели, отдающая описания из очереди."""

    def __init__(self, responses):
        self.responses = responses
        self.calls = 0

    def initialize(self):
        pass

    def unload(self):
        pass

    def describe_image(self, _image):
        res = self.responses[min(self.calls, len(self.responses) - 1)]
        self.calls += 1
        return res


def test_single_video_aggregation(monkeypatch, tmp_path):
    """Проверяет, что описание видео выбирается из нескольких кадров как наиболее частое."""
    # Создаем тестовый "видео" файл
    video_path = tmp_path / "test_video.mp4"
    video_path.write_text("dummy content")

    # Подготовим фиктивные кадры (3 кадра)
    frames = [
        Image.new("RGB", (10, 10), color="red"),
        Image.new("RGB", (10, 10), color="green"),
        Image.new("RGB", (10, 10), color="blue"),
    ]

    # Ответы модели: два одинаковых и один отличный
    responses = ["scene", "scene", "other"]
    dummy_model = DummyModel(responses)

    # Патчим извлечение кадров, чтобы не открывать реальное видео
    monkeypatch.setattr(
        MediaProcessor,
        "get_video_frames",
        lambda *args, **kwargs: frames,
    )

    # Собираем renamer вручную без тяжелой инициализации моделей
    renamer = MediaFileRenamer.__new__(MediaFileRenamer)
    renamer.dry_run = True
    renamer.max_workers = 1
    renamer.model_name = "dummy"
    renamer.device = "cpu"
    renamer.model = dummy_model
    renamer.operation_logger = OperationLogger(tmp_path / "log.json")
    renamer.model_lock = Lock()

    # Выполняем обработку
    success = renamer.process_media_file(video_path)
    assert success, "Обработка видео не должна падать"

    # Ожидаем, что итоговое описание — самое частое
    last_entry = renamer.operation_logger.operations[-1]
    assert last_entry["description"] == Counter(responses).most_common(1)[0][0]
    assert last_entry["file_type"] == "video"
    # Имя должно измениться в режиме dry-run (лог отражает новое имя)
    assert last_entry["new_name"].endswith(".mp4")
