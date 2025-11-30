"""
Обработка медиа файлов - извлечение кадров из видео и загрузка изображений
"""

import logging
from pathlib import Path
from typing import Optional, List
import cv2
from PIL import Image

from config import (
    IMAGE_EXTENSIONS,
    VIDEO_EXTENSIONS,
    VIDEO_FRAME_SAMPLE_RATE,
    VIDEO_FRAME_INTERVAL_SECONDS,
    VIDEO_MAX_FRAMES,
)

logger = logging.getLogger(__name__)


class MediaProcessor:
    """Обработка медиа файлов"""
    
    @staticmethod
    def is_image(file_path: Path) -> bool:
        """Проверяет, является ли файл изображением"""
        return file_path.suffix.lower() in IMAGE_EXTENSIONS
    
    @staticmethod
    def is_video(file_path: Path) -> bool:
        """Проверяет, является ли файл видео"""
        return file_path.suffix.lower() in VIDEO_EXTENSIONS
    
    @staticmethod
    def load_image(file_path: Path) -> Optional[Image.Image]:
        """
        Загружает изображение
        
        Args:
            file_path: Путь к файлу изображения
            
        Returns:
            PIL Image объект или None в случае ошибки
        """
        try:
            image = Image.open(file_path)
            # Конвертируем в RGB если необходимо
            if image.mode != 'RGB':
                image = image.convert('RGB')
            return image
        except Exception as e:
            logger.error(f"Ошибка при загрузке изображения {file_path}: {e}")
            return None
    
    @staticmethod
    def extract_video_frames(
        file_path: Path,
        sample_rate: int = VIDEO_FRAME_SAMPLE_RATE,
        max_frames: int = 5
    ) -> List[Image.Image]:
        """
        Извлекает кадры из видео
        
        Args:
            file_path: Путь к видеофайлу
            sample_rate: Коэффициент извлечения кадров (каждый N-й кадр)
            max_frames: Максимальное количество кадров
            
        Returns:
            Список PIL Image объектов
        """
        frames = []
        try:
            cap = cv2.VideoCapture(str(file_path))
            
            if not cap.isOpened():
                logger.error(f"Не удается открыть видеофайл: {file_path}")
                return frames
            
            frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
            fps = cap.get(cv2.CAP_PROP_FPS)
            
            logger.info(
                f"Обработка видео: {file_path.name} "
                f"({frame_count} кадров, {fps:.1f} fps)"
            )
            
            frame_idx = 0
            while frame_idx < frame_count and len(frames) < max_frames:
                cap.set(cv2.CAP_PROP_POS_FRAMES, frame_idx)
                ret, frame = cap.read()
                
                if not ret:
                    break
                
                # Конвертируем BGR в RGB
                frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                image = Image.fromarray(frame_rgb)
                frames.append(image)
                
                frame_idx += sample_rate
            
            cap.release()
            logger.info(f"Извлечено {len(frames)} кадров из видео")
            
        except Exception as e:
            logger.error(f"Ошибка при обработке видео {file_path}: {e}")
        
        return frames
    
    @staticmethod
    def get_best_video_frame(
        file_path: Path,
        sample_rate: int = VIDEO_FRAME_SAMPLE_RATE
    ) -> Optional[Image.Image]:
        """
        Извлекает первый значимый кадр из видео (пропускает полностью черные кадры)
        
        Args:
            file_path: Путь к видеофайлу
            sample_rate: Коэффициент извлечения кадров
            
        Returns:
            PIL Image объект или None
        """
        try:
            cap = cv2.VideoCapture(str(file_path))
            
            if not cap.isOpened():
                return None
            
            frame_idx = 0
            max_attempts = 30  # Попробуем 30 кадров
            
            while frame_idx < max_attempts:
                cap.set(cv2.CAP_PROP_POS_FRAMES, frame_idx)
                ret, frame = cap.read()
                
                if not ret:
                    break
                
                # Проверяем, не полностью ли черный кадр
                if cv2.countNonZero(cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)) > 0:
                    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                    image = Image.fromarray(frame_rgb)
                    cap.release()
                    return image
                
                frame_idx += sample_rate
            
            cap.release()
        
        except Exception as e:
            logger.error(f"Ошибка при извлечении кадра из видео {file_path}: {e}")
        
        return None

    @staticmethod
    def get_video_frames(
        file_path: Path,
        interval_seconds: float = VIDEO_FRAME_INTERVAL_SECONDS,
        max_frames: int = VIDEO_MAX_FRAMES
    ) -> List[Image.Image]:
        """
        Извлекает несколько кадров из видео с заданным интервалом по времени.
        
        Args:
            file_path: Путь к видеофайлу
            interval_seconds: Интервал между кадрами в секундах
            max_frames: Максимальное количество кадров
        
        Returns:
            Список PIL Image объектов
        """
        frames: List[Image.Image] = []
        try:
            cap = cv2.VideoCapture(str(file_path))
            if not cap.isOpened():
                logger.error(f"Не удается открыть видеофайл: {file_path}")
                return frames
            
            fps = cap.get(cv2.CAP_PROP_FPS) or 0
            if fps <= 0:
                fps = 25  # разумный дефолт
            step = max(1, int(fps * interval_seconds))
            
            frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
            idx = 0
            while idx < frame_count and len(frames) < max_frames:
                cap.set(cv2.CAP_PROP_POS_FRAMES, idx)
                ret, frame = cap.read()
                if not ret:
                    break
                frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                frames.append(Image.fromarray(frame_rgb))
                idx += step
            
            cap.release()
            logger.info(f"Извлечено {len(frames)} кадров из видео {file_path.name}")
        except Exception as e:
            logger.error(f"Ошибка при извлечении кадров из видео {file_path}: {e}")
        
        return frames
