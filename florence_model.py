"""
Работа с моделью Florence для описания изображений
"""

import logging
import torch
from PIL import Image

logger = logging.getLogger(__name__)


class FlorenceModel:
    """Обертка для работы с моделью Florence"""
    
    def __init__(self, model_id: str = None, device: str = None, language: str = "en"):  # type: ignore
        from config import FLORENCE_MODEL_ID, DEVICE, MAX_DESCRIPTION_LENGTH, MAX_FILENAME_LENGTH, MODEL_PROMPTS
        
        self.model_id = model_id or FLORENCE_MODEL_ID
        self.device = device or DEVICE
        self.max_description_length = MAX_DESCRIPTION_LENGTH
        self.max_filename_length = MAX_FILENAME_LENGTH
        self.language = language
        self.model_prompts = MODEL_PROMPTS
        self.model = None
        self.processor = None
        self._initialized = False
    
    def initialize(self):
        """Инициализирует модель и процессор"""
        if self._initialized:
            return
        
        logger.info(f"Загрузка модели Florence: {self.model_id}")
        logger.info(f"Устройство обработки: {self.device}")
        
        try:
            from transformers import AutoProcessor, AutoModelForCausalLM
            
            use_cuda = self.device == "cuda" and torch.cuda.is_available()
            # Используем float32 даже на GPU, чтобы избежать несовпадения dtype (bias half vs input float)
            torch_dtype = torch.float32
            
            # Загружаем процессор
            logger.info("Загрузка процессора...")
            self.processor = AutoProcessor.from_pretrained(
                self.model_id,
                trust_remote_code=True
            )
            
            # Загружаем модель с параметрами совместимости
            logger.info("Загрузка модели (это может занять некоторое время)...")
            load_kwargs = {
                "torch_dtype": torch_dtype,
                "trust_remote_code": True,
                "low_cpu_mem_usage": True,
                # Принудительно используем eager attention, чтобы избежать проблем с sdpa/flash_attn
                "attn_implementation": "eager",
            }
            
            # На GPU используем device_map="auto"
            if use_cuda:
                load_kwargs["device_map"] = "auto"
            
            self.model = AutoModelForCausalLM.from_pretrained(
                self.model_id,
                **load_kwargs,
            )
            
            # Переносим модель на устройство только если не используем device_map
            if not use_cuda:
                self.model = self.model.to(self.device)
            self.model.eval()  # Переводим в режим оценки
            
            self._initialized = True
            logger.info("✓ Модель Florence успешно загружена")
            
        except ImportError as e:
            logger.error(f"Ошибка импорта: {e}")
            logger.error("Убедитесь, что установлены зависимости: pip install -r requirements.txt")
            raise
        except Exception as e:
            logger.error(f"Ошибка при загрузке модели Florence: {e}")
            logger.error("Попробуйте:")
            logger.error("1. Обновить зависимости: pip install --upgrade transformers torch")
            logger.error("2. Использовать device=cpu: python main.py --device cpu")
            raise
    
    def describe_image(self, image: Image.Image) -> str:
        """
        Описывает изображение с помощью Florence
        
        Args:
            image: PIL Image объект
            
        Returns:
            Строка с описанием изображения
        """
        if not self._initialized:
            self.initialize()
        
        try:
            if self.model is None or self.processor is None:
                logger.error("Модель не инициализирована")
                return "unknown"
            
            if image is None:
                logger.error("Изображение равно None")
                return "image"
            
            # Убеждаемся, что изображение в формате RGB и имеет корректный размер
            if image.mode != 'RGB':
                image = image.convert('RGB')
            if image.size[0] == 0 or image.size[1] == 0:
                logger.error(f"Изображение имеет неверный размер: {image.size}")
                return "image"
            
            lang_key = self.language if self.language in self.model_prompts else ("ru" if self.language.startswith("ru") else "en")
            prompt = (
                self.model_prompts.get(lang_key, {}).get("florence")
                or self.model_prompts.get(lang_key, {}).get("default")
                or "<CAPTION>"
            )
            
            try:
                inputs = self.processor(
                    images=image,
                    text=prompt,
                    return_tensors="pt"
                )
            except TypeError as e:
                logger.debug(f"Процессор не принимает text, пробуем без него: {e}")
                inputs = self.processor(
                    images=image,
                    return_tensors="pt"
                )
            
            if not inputs or "pixel_values" not in inputs:
                logger.error("processor не вернул pixel_values, описание невозможно")
                return "image"
            
            # Переносим тензоры на устройство модели
            # Приводим тензоры к нужному устройству:
            # - input_ids/attention_mask сохраняем в целочисленном dtype
            # - визуальные тензоры приводим к dtype модели
            converted_inputs = {}
            for k, v in inputs.items():
                if not isinstance(v, torch.Tensor):
                    converted_inputs[k] = v
                    continue
                if k in {"input_ids", "attention_mask"}:
                    converted_inputs[k] = v.to(self.model.device)
                else:
                    converted_inputs[k] = v.to(self.model.device, dtype=self.model.dtype)
            
            inputs = converted_inputs
            
            gen_inputs = {k: v for k, v in inputs.items() if isinstance(v, torch.Tensor)}
            
            with torch.no_grad():
                generated_ids = self.model.generate(
                    **gen_inputs,
                    max_new_tokens=min(self.max_description_length, self.max_filename_length),
                    num_beams=1,
                    do_sample=False,
                    use_cache=False,
                )
            
            generated_text = self.processor.batch_decode(
                generated_ids,
                skip_special_tokens=False
            )[0]
            
            description = self._clean_description(generated_text)
            
            # Усечем описание до разумной длины для имени файла
            max_len = min(self.max_description_length, self.max_filename_length)
            if len(description) > max_len:
                words = description.split()
                acc = []
                current_len = 0
                for word in words:
                    add_len = len(word) + (1 if acc else 0)
                    if current_len + add_len > max_len:
                        break
                    acc.append(word)
                    current_len += add_len
                description = " ".join(acc) if acc else description[:max_len].rstrip()
            
            if not description or len(description) < 3:
                description = "image"
            
            return description
        
        except torch.cuda.OutOfMemoryError:
            logger.error("Недостаточно памяти GPU. Попробуйте --device cpu или меньше потоков")
            return "unknown"
        except Exception as e:
            logger.error(f"Ошибка при описании изображения: {type(e).__name__}: {e}")
            import traceback
            logger.debug(f"Traceback: {traceback.format_exc()}")
            return "unknown"
    
    def _clean_description(self, text: str) -> str:
        """Очищает описание от специальных токенов"""
        # Убираем теги и специальные токены
        text = text.replace("<CAPTION>", "").strip()
        text = text.replace("</s>", "").strip()
        text = text.replace("<|end|>", "").strip()
        text = text.replace("[/CAPTION]", "").strip()
        
        # Убираем начальные/конечные специальные символы
        while text and text[0] in "<[>":
            text = text[1:].strip()
        
        # Убираем артефакты в начале (типичные "sA", "aA", "s>" которые иногда появляются)
        if len(text) > 2 and text[0] in 'sS' and text[1] in 'AaE>':
            text = text[2:].strip()
        elif len(text) > 1 and text[0] in 'sS' and text[1] == '>':
            text = text[2:].strip()
        
        # Получаем первое предложение (до точки)
        if '.' in text:
            text = text.split('.')[0].strip()
        
        # Убираем лишние пробелы
        text = ' '.join(text.split())
        
        return text
    
    def unload(self):
        """Выгружает модель из памяти"""
        try:
            if self.model is not None:
                del self.model
            if self.processor is not None:
                del self.processor
            self._initialized = False
            
            # Очищаем кэш CUDA если используется
            if self.device == "cuda":
                torch.cuda.empty_cache()
            
            logger.info("✓ Модель Florence выгружена из памяти")
        except Exception as e:
            logger.error(f"Ошибка при выгрузке модели: {e}")
