"""
Работа с открытыми моделями описания изображений (LLaVA, Qwen2.5-VL, InternVL, MobileVLM)
"""

import logging
from typing import Optional
import torch
from PIL import Image
from config import MAX_DESCRIPTION_LENGTH, MAX_FILENAME_LENGTH, MODEL_PROMPTS

logger = logging.getLogger(__name__)


class OpenVisionModel:
    """Базовый класс для открытых vision моделей"""
    
    def __init__(self, model_name: str, device: str = "cuda", language: str = "en"):
        """
        Инициализирует модель
        
        Args:
            model_name: Идентификатор модели (как в Hugging Face)
            device: Устройство (cuda или cpu)
        """
        self.model_name = model_name
        self.device = device
        self.language = language
        self.model = None
        self.processor = None
        self._initialized = False
        self.max_description_length = MAX_DESCRIPTION_LENGTH
        self.max_filename_length = MAX_FILENAME_LENGTH
        self.target_length_chars = min(self.max_description_length, self.max_filename_length)
        self.model_prompts = MODEL_PROMPTS
    
    def initialize(self):
        """Инициализирует модель - переопределяется в подклассах"""
        raise NotImplementedError
    
    def describe_image(self, image: Image.Image) -> str:
        """Описывает изображение - переопределяется в подклассах"""
        raise NotImplementedError
    
    def unload(self):
        """Выгружает модель"""
        try:
            if self.model is not None:
                del self.model
            if self.processor is not None:
                del self.processor
            self._initialized = False
            
            if self.device == "cuda":
                torch.cuda.empty_cache()
            
            logger.info(f"✓ Модель {self.model_name} выгружена из памяти")
        except Exception as e:
            logger.error(f"Ошибка при выгрузке модели: {e}")
    
    def _clean_description(self, text: str) -> str:
        """Очищает описание от лишних символов"""
        text = text.strip('"\'')
        
        if '.' in text:
            text = text.split('.')[0].strip()
        
        text = ' '.join(text.split())
        
        return text
    
    def _apply_length_limits(self, text: str) -> str:
        """Обрезает описание по лимитам длины"""
        limit = min(self.max_description_length, self.max_filename_length)
        if len(text) <= limit:
            return text
        words = text.split()
        acc = []
        current_len = 0
        for word in words:
            add_len = len(word) + (1 if acc else 0)
            if current_len + add_len > limit:
                break
            acc.append(word)
            current_len += add_len
        if acc:
            return " ".join(acc)
        return text[:limit].rstrip()

    def _get_prompt(self, model_key: str = "default") -> str:
        lang_key = self.language if self.language in self.model_prompts else ("ru" if self.language.startswith("ru") else "en")
        prompts = self.model_prompts.get(lang_key, {})
        return prompts.get(model_key) or prompts.get("default") or ""


class LLaVAModel(OpenVisionModel):
    """LLaVA модель для описания изображений"""
    
    def initialize(self):
        """Инициализирует LLaVA модель"""
        if self._initialized:
            return
        
        try:
            from transformers import AutoProcessor, LlavaForConditionalGeneration
            
            logger.info(f"Загрузка модели LLaVA: {self.model_name}")
            logger.info(f"Устройство обработки: {self.device}")
            
            logger.info("Загрузка процессора...")
            self.processor = AutoProcessor.from_pretrained(self.model_name)
            
            logger.info("Загрузка модели (это может занять время)...")
            self.model = LlavaForConditionalGeneration.from_pretrained(
                self.model_name,
                torch_dtype=torch.float32,
                device_map=self.device,
                low_cpu_mem_usage=True
            )
            
            self._initialized = True
            logger.info("✓ Модель LLaVA успешно загружена")
            
        except ImportError as e:
            logger.error(f"Ошибка импорта: {e}")
            logger.error("Убедитесь, что установлены зависимости: pip install -r requirements.txt")
            raise
        except Exception as e:
            logger.error(f"Ошибка при загрузке LLaVA: {e}")
            raise
    
    def describe_image(self, image: Image.Image) -> str:
        """Описывает изображение с помощью LLaVA"""
        if not self._initialized:
            self.initialize()
        
        try:
            if image is None:
                logger.error("Изображение равно None")
                return "unknown"
            
            if image.mode != 'RGB':
                image = image.convert('RGB')
            
            base_prompt = self._get_prompt("qwen")
            if not base_prompt:
                base_prompt = "Describe this image in English with a short single sentence."
            if "{max_chars}" in base_prompt:
                prompt = base_prompt.format(max_chars=self.target_length_chars)
            else:
                prompt = f"{base_prompt} (no more than {self.target_length_chars} characters)."
            
            inputs = self.processor(prompt, image, return_tensors='pt').to(self.device)
            
            with torch.no_grad():
                output = self.model.generate(
                    **inputs,
                    max_new_tokens=min(self.max_description_length, self.max_filename_length)
                )
            
            description = self.processor.decode(output[0], skip_special_tokens=True)
            description = description.replace(prompt, "").strip()
            description = self._clean_description(description)
            description = self._apply_length_limits(description)
            
            if not description or len(description) < 3:
                description = "image"
            
            return description
        
        except Exception as e:
            logger.error(f"Ошибка при описании изображения LLaVA: {type(e).__name__}: {e}")
            return "unknown"


class QwenVLModel(OpenVisionModel):
    """Qwen2.5-VL модель для описания изображений"""
    
    def initialize(self):
        """Инициализирует Qwen2.5-VL модель локально"""
        if self._initialized:
            return
        
        try:
            from transformers import AutoProcessor, Qwen2_5_VLForConditionalGeneration
            
            logger.info(f"Загрузка модели Qwen2.5-VL: {self.model_name}")
            logger.info(f"Устройство обработки: {self.device}")
            
            logger.info("Загрузка процессора...")
            self.processor = AutoProcessor.from_pretrained(
                self.model_name, 
                trust_remote_code=True
            )
            
            logger.info("Загрузка модели (это может занять 10-30 минут)...")
            logger.info("⏳ Загружаются веса модели (~14GB) - процесс долгий, пожалуйста ждите...")
            
            # Используем специализированный класс Qwen2_5_VLForConditionalGeneration
            # который имеет метод generate для инференса
            use_fp16 = torch.cuda.is_available()
            torch_dtype = torch.float16 if use_fp16 else None
            
            self.model = Qwen2_5_VLForConditionalGeneration.from_pretrained(
                self.model_name,
                torch_dtype=torch_dtype,      # используем float16 для экономии памяти на GPU
                device_map="auto",            # раскинет по доступным GPU/CPU
                trust_remote_code=True,
                low_cpu_mem_usage=True        # экономим RAM при загрузке
            )
            
            self._initialized = True
            logger.info("✓ Модель Qwen2.5-VL успешно загружена")
            
        except ImportError as e:
            logger.error(f"Ошибка импорта: {e}")
            logger.error("Убедитесь, что установлены зависимости: pip install -r requirements.txt")
            raise
        except Exception as e:
            logger.error(f"Ошибка при загрузке Qwen2.5-VL: {e}")
            logger.error("⚠️ Qwen2.5-VL имеет проблемы с локальной загрузкой на вашем оборудовании")
            logger.error("💡 Рекомендуется использовать Florence-2-base или другие модели")
            raise
    
    def describe_image(self, image: Image.Image) -> str:
        """Описывает изображение с помощью Qwen2.5-VL"""
        if not self._initialized:
            self.initialize()
        
        try:
            if image is None:
                logger.error("Изображение равно None")
                return "unknown"
            
            if image.mode != 'RGB':
                image = image.convert('RGB')
            
            # Формируем сообщение в формате Qwen-VL
            messages = [
                {
                    "role": "user",
                    "content": [
                        {"type": "image", "image": image},
                        {
                            "type": "text",
                            "text": (
                                f"Опиши это изображение на русском одним коротким предложением, не более {self.target_length_chars} символов."
                                if self.language.startswith('ru')
                                else f"Describe this image in English with a short single sentence, no more than {self.target_length_chars} characters."
                            )
                        },
                    ],
                }
            ]
            
            # Применяем chat template (обязательно для Qwen2.5-VL)
            text = self.processor.apply_chat_template(
                messages,
                tokenize=False,
                add_generation_prompt=True,
            )
            
            # Обработка изображения и видео (для Qwen2.5-VL)
            try:
                from qwen_vl_utils import process_vision_info
                image_inputs, video_inputs = process_vision_info(messages)
            except ImportError:
                # Fallback если qwen_vl_utils недоступна
                logger.warning("qwen_vl_utils не установлена, используем простой способ")
                image_inputs = [image]
                video_inputs = None  # Важно: None вместо []
            
            # Подготовка входных данных
            inputs = self.processor(
                text=[text],
                images=image_inputs,
                videos=video_inputs,
                padding=True,
                return_tensors="pt",
            ).to(self.model.device)
            
            with torch.no_grad():
                generated_ids = self.model.generate(
                    **inputs,
                    max_new_tokens=min(self.max_description_length, self.max_filename_length),
                )
            
            # Обрезаем префикс prompt'а
            generated_ids_trimmed = [
                out_ids[len(in_ids):]
                for in_ids, out_ids in zip(inputs.input_ids, generated_ids)
            ]
            
            description = self.processor.batch_decode(
                generated_ids_trimmed,
                skip_special_tokens=True,
                clean_up_tokenization_spaces=True,
            )[0]
            
            description = self._clean_description(description)
            description = self._apply_length_limits(description)
            
            if not description or len(description) < 3:
                description = "image"
            
            return description
        
        except Exception as e:
            logger.error(f"Ошибка при описании изображения Qwen2.5-VL: {type(e).__name__}: {e}")
            return "unknown"


class InternVLModel(OpenVisionModel):
    """InternVL модель для описания изображений"""
    
    def initialize(self):
        """Инициализирует InternVL модель"""
        if self._initialized:
            return
        
        try:
            from transformers import AutoProcessor, AutoModel
            
            logger.info(f"Загрузка модели InternVL: {self.model_name}")
            logger.info(f"Устройство обработки: {self.device}")
            
            logger.info("Загрузка процессора...")
            self.processor = AutoProcessor.from_pretrained(
                self.model_name,
                trust_remote_code=True
            )
            
            logger.info("Загрузка модели (это может занять время)...")
            self.model = AutoModel.from_pretrained(
                self.model_name,
                torch_dtype=torch.float32,
                device_map=self.device,
                trust_remote_code=True,
                low_cpu_mem_usage=True
            )
            
            self._initialized = True
            logger.info("✓ Модель InternVL успешно загружена")
            
        except ImportError as e:
            logger.error(f"Ошибка импорта: {e}")
            raise
        except Exception as e:
            logger.error(f"Ошибка при загрузке InternVL: {e}")
            raise
    
    def describe_image(self, image: Image.Image) -> str:
        """Описывает изображение с помощью InternVL"""
        if not self._initialized:
            self.initialize()
        
        try:
            if image is None:
                logger.error("Изображение равно None")
                return "unknown"
            
            if image.mode != 'RGB':
                image = image.convert('RGB')
            
            if self.language.startswith("ru"):
                prompt = f"Опиши это изображение одним предложением на русском, не более {self.target_length_chars} символов."
            else:
                base_prompt = self._get_prompt("default")
                if not base_prompt:
                    base_prompt = "Describe this image in one sentence."
                if "{max_chars}" in base_prompt:
                    prompt = base_prompt.format(max_chars=self.target_length_chars)
                else:
                    prompt = f"{base_prompt} (no more than {self.target_length_chars} characters)."
            
            inputs = self.processor(prompt, image, return_tensors='pt').to(self.device)
            
            with torch.no_grad():
                output = self.model.generate(**inputs, max_new_tokens=100)
            
            description = self.processor.decode(output[0], skip_special_tokens=True)
            description = description.replace(prompt, "").strip()
            description = self._clean_description(description)
            description = self._apply_length_limits(description)
            
            if not description or len(description) < 3:
                description = "image"
            
            return description
        
        except Exception as e:
            logger.error(f"Ошибка при описании изображения InternVL: {type(e).__name__}: {e}")
            return "unknown"


class MobileVLMModel(OpenVisionModel):
    """MobileVLM - легкая модель для быстрой обработки"""
    
    def initialize(self):
        """Инициализирует MobileVLM модель"""
        if self._initialized:
            return
        
        try:
            from transformers import AutoProcessor, LlavaForConditionalGeneration
            
            logger.info(f"Загрузка модели MobileVLM: {self.model_name}")
            logger.info(f"Устройство обработки: {self.device}")
            
            logger.info("Загрузка процессора...")
            self.processor = AutoProcessor.from_pretrained(self.model_name)
            
            logger.info("Загрузка модели (это может занять время)...")
            self.model = LlavaForConditionalGeneration.from_pretrained(
                self.model_name,
                torch_dtype=torch.float32,
                device_map=self.device,
                low_cpu_mem_usage=True
            )
            
            self._initialized = True
            logger.info("✓ Модель MobileVLM успешно загружена")
            
        except ImportError as e:
            logger.error(f"Ошибка импорта: {e}")
            raise
        except Exception as e:
            logger.error(f"Ошибка при загрузке MobileVLM: {e}")
            raise
    
    def describe_image(self, image: Image.Image) -> str:
        """Описывает изображение с помощью MobileVLM"""
        if not self._initialized:
            self.initialize()
        
        try:
            if image is None:
                logger.error("Изображение равно None")
                return "unknown"
            
            if image.mode != 'RGB':
                image = image.convert('RGB')
            
            if self.language.startswith("ru"):
                prompt = f"Опиши это изображение одним предложением на русском, не более {self.target_length_chars} символов."
            else:
                base_prompt = self._get_prompt("default")
                if not base_prompt:
                    base_prompt = "Describe this image in one sentence."
                if "{max_chars}" in base_prompt:
                    prompt = base_prompt.format(max_chars=self.target_length_chars)
                else:
                    prompt = f"{base_prompt} (no more than {self.target_length_chars} characters)."
            
            inputs = self.processor(prompt, image, return_tensors='pt').to(self.device)
            
            with torch.no_grad():
                output = self.model.generate(**inputs, max_new_tokens=100)
            
            description = self.processor.decode(output[0], skip_special_tokens=True)
            description = description.replace(prompt, "").strip()
            description = self._clean_description(description)
            description = self._apply_length_limits(description)
            
            if not description or len(description) < 3:
                description = "image"
            
            return description
        
        except Exception as e:
            logger.error(f"Ошибка при описании изображения MobileVLM: {type(e).__name__}: {e}")
            return "unknown"
