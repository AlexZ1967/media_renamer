import os

# --- зачистка прокси, чтобы gradio/httpx не падали на socks:// ---
for var in ("HTTP_PROXY", "HTTPS_PROXY", "ALL_PROXY", "http_proxy", "https_proxy", "all_proxy"):
    os.environ.pop(var, None)

import re
import unicodedata
from pathlib import Path
from typing import List, Any, Union, Tuple

import torch
from PIL import Image
import cv2
import numpy as np

import gradio as gr
from transformers import Qwen2_5_VLForConditionalGeneration, AutoProcessor
from qwen_vl_utils import process_vision_info

# ==============================
# 1. ЗАГРУЗКА МОДЕЛИ QWEN2.5-VL
# ==============================

MODEL_ID = "Qwen/Qwen2.5-VL-7B-Instruct"

print("Загружаю модель Qwen2.5-VL...")
model = Qwen2_5_VLForConditionalGeneration.from_pretrained(
    MODEL_ID,
    dtype="auto",          # вместо torch_dtype (новый аргумент)
    device_map="auto",
)
processor = AutoProcessor.from_pretrained(MODEL_ID)
device = model.device
print("Модель загружена на", device)

# Сколько максимум элементов показываем в UI
MAX_ITEMS = 30


# ======================================
# 2. УТИЛИТЫ: ИМЯ ФАЙЛА И ОГРАНИЧЕНИЯ
# ======================================

def make_filename_from_caption(
    caption: str,
    language: str,
    default: str = "file",
    max_len: int = 60,
) -> str:
    """
    Делает безопасное имя файла из текста:
    - language == "en": только ASCII
    - language == "ru": оставляем кириллицу и латиницу
    - режем длину и заменяем пробелы на _
    """
    text = (caption or "").strip()
    if not text:
        return default

    text = unicodedata.normalize("NFKD", text)

    if language == "en":
        # только ASCII
        text = text.encode("ascii", "ignore").decode("ascii")

    # выкидываем все кроме букв/цифр/пробелов/_/-
    text = "".join(ch for ch in text if not unicodedata.combining(ch))
    text = re.sub(r"[^a-zA-Z0-9а-яА-ЯёЁ _-]+", "", text)

    # схлопываем пробелы
    text = re.sub(r"\s+", " ", text).strip()

    if not text:
        text = default

    if len(text) > max_len:
        text = text[:max_len].rstrip()

    text = text.replace(" ", "_")

    return text or default


def sanitize_free_name(name: str) -> str:
    """Лёгкая чистка пользовательского имени (лучше не ломать пути слэшами)."""
    if not name:
        return ""
    name = name.strip()
    name = re.sub(r"[\\/]+", "_", name)
    return name


# =======================================
# 3. ОПИСАНИЕ PIL-ИЗОБРАЖЕНИЯ ЧЕРЕЗ QWEN
# =======================================

def describe_pil_image(image: Image.Image, language: str) -> str:
    """Описывает PIL-изображение одним коротким предложением."""
    if language == "en":
        text_prompt = (
            "Describe the content of this image in one short, clear sentence in English "
            "(no more than 12 words). No extra comments, only the description."
        )
    else:
        text_prompt = (
            "Опиши содержимое этого изображения одним коротким, понятным предложением "
            "на русском языке (не больше 12 слов). "
            "Без лишних пояснений, только само описание."
        )

    messages = [
        {
            "role": "user",
            "content": [
                {"type": "image", "image": image},
                {"type": "text", "text": text_prompt},
            ],
        }
    ]

    chat_text = processor.apply_chat_template(
        messages,
        tokenize=False,
        add_generation_prompt=True,
    )
    image_inputs, video_inputs = process_vision_info(messages)

    inputs = processor(
        text=[chat_text],
        images=image_inputs,
        videos=video_inputs,
        padding=True,
        return_tensors="pt",
    ).to(device)

    with torch.no_grad():
        generated_ids = model.generate(
            **inputs,
            max_new_tokens=64,
        )

    generated_ids_trimmed = [
        out_ids[len(in_ids):]
        for in_ids, out_ids in zip(inputs.input_ids, generated_ids)
    ]

    output_text = processor.batch_decode(
        generated_ids_trimmed,
        skip_special_tokens=True,
        clean_up_tokenization_spaces=True,
    )[0]

    return (output_text or "").strip()


# =======================================
# 4. ВЫТАЩИТЬ СРЕДНИЙ КАДР ВИДЕО КАК PIL
# =======================================

def get_video_middle_frame_pil(video_path: str) -> Image.Image:
    cap = cv2.VideoCapture(video_path)
    frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

    if frame_count <= 0:
        cap.release()
        raise RuntimeError("Видео пустое или не читается")

    middle_frame_idx = frame_count // 2
    cap.set(cv2.CAP_PROP_POS_FRAMES, middle_frame_idx)
    ret, frame = cap.read()
    cap.release()

    if not ret:
        raise RuntimeError("Не удалось прочитать кадр из видео")

    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    image = Image.fromarray(frame_rgb)
    return image


# =======================================
# 5. СБОР ФАЙЛОВ И ИХ АНАЛИЗ
# =======================================

def collect_media_files_from_selection(
    selection: Union[str, List[str], None],
    do_images: bool,
    do_videos: bool,
) -> List[Path]:
    """
    selection: значение из FileExplorer (str или list[str]).
    Возвращаем список файлов (один уровень, без рекурсии).
    """
    if not selection:
        return []

    paths: List[Path] = []

    if isinstance(selection, list):
        raw_paths = selection
    else:
        raw_paths = [selection]

    for sel in raw_paths:
        if not sel:
            continue
        p = Path(sel).expanduser()
        if p.is_dir():
            # файлы только из этой директории
            for item in sorted(p.iterdir()):
                if item.is_file():
                    paths.append(item)
        elif p.is_file():
            paths.append(p)

    img_exts = {".jpg", ".jpeg", ".png", ".webp", ".bmp"}
    vid_exts = {".mp4", ".mov", ".mkv", ".avi"}

    result: List[Path] = []
    for p in paths:
        ext = p.suffix.lower()
        if do_images and ext in img_exts:
            result.append(p)
        elif do_videos and ext in vid_exts:
            result.append(p)

    # убираем дубли
    uniq = list(dict.fromkeys(result))
    return uniq[:MAX_ITEMS]  # ограничим кол-во, чтобы UI не взорвался


def analyze_media_core(
    selection: Union[str, List[str], None],
    do_images: bool,
    do_videos: bool,
    language: str,
) -> Tuple[List[dict], List[np.ndarray], List[str], str]:
    """
    Возвращает:
      - meta_list: [{src, type, caption, default_name}, ...]
      - images: список numpy-массивов (для UI)
      - names: список предложенных имён (без расширения)
      - лог строкой
    """
    files = collect_media_files_from_selection(selection, do_images, do_videos)
    if not files:
        return [], [], [], "Подходящих файлов не найдено."

    meta_list: List[dict] = []
    images: List[np.ndarray] = []
    names: List[str] = []
    logs: List[str] = []

    logs.append(f"Найдено файлов (ограничено {MAX_ITEMS}): {len(files)}")
    logs.append(f"Язык: {'русский' if language == 'ru' else 'английский'}\n")

    for idx, path in enumerate(files, start=1):
        ext = path.suffix.lower()
        file_type = "image" if ext in {".jpg", ".jpeg", ".png", ".webp", ".bmp"} else "video"
        logs.append(f"[{idx}/{len(files)}] {file_type.upper()} {path}")

        try:
            if file_type == "image":
                img = Image.open(path).convert("RGB")
            else:
                img = get_video_middle_frame_pil(str(path))

            caption = describe_pil_image(img, language)

            logs.append(f"  Описание: {caption}")

            base_name = make_filename_from_caption(
                caption or path.stem,
                language=language,
                default=path.stem or (file_type),
            )

            meta_list.append(
                {
                    "src": str(path),   # <<< ВАЖНО: больше не 'path'
                    "type": file_type,
                    "caption": caption,
                    "default_name": base_name,
                }
            )
            images.append(np.array(img))  # для UI
            names.append(base_name)

        except Exception as e:
            logs.append(f"  !!! Ошибка при обработке {path}: {e}")

    log_text = "\n".join(logs)
    return meta_list, images, names, log_text


def analyze_media_ui(selection, do_images, do_videos, language):
    meta, imgs, names, log = analyze_media_core(selection, do_images, do_videos, language)

    outputs: List[Any] = []
    count = len(imgs)

    for i in range(MAX_ITEMS):
        if i < count:
            outputs.append(gr.update(value=imgs[i], visible=True))
            outputs.append(gr.update(value=names[i], visible=True))
        else:
            outputs.append(gr.update(value=None, visible=False))
            outputs.append(gr.update(value="", visible=False))

    # meta в state
    outputs.append(meta)
    outputs.append(log)
    return tuple(outputs)


# =======================================
# 6. ПЕРЕИМЕНОВАНИЕ ПО СОСТОЯНИЮ + ИМЕНАМ
# =======================================

def rename_from_state(meta: List[dict], *name_values) -> str:
    """
    meta: список словарей [{src, type, caption, default_name}, ...]
    name_values: список строк из текстбоксов под картинками (new_name)
    """
    if not meta:
        return "Нет данных для переименования."

    logs: List[str] = []
    renamed_count = 0
    skipped_count = 0

    for i, info in enumerate(meta):
        if i >= len(name_values):
            break

        original_path_str = info.get("src")  # <<< ВАЖНО: src, не path
        if not original_path_str:
            continue

        p = Path(original_path_str)

        if not p.exists():
            logs.append(f"[SKIP] Файл не найден: {original_path_str}")
            skipped_count += 1
            continue

        new_name_raw = name_values[i]
        new_name_str = sanitize_free_name(str(new_name_raw or "").strip())
        if not new_name_str:
            logs.append(f"[SKIP] Пустое новое имя для: {p.name}")
            skipped_count += 1
            continue

        target = p.with_name(new_name_str + p.suffix.lower())

        if target == p:
            logs.append(f"[SKIP] Имя без изменений: {p.name}")
            skipped_count += 1
            continue

        if target.exists():
            base = new_name_str
            j = 1
            while True:
                candidate = p.with_name(f"{base}_{j}{p.suffix.lower()}")
                if not candidate.exists():
                    target = candidate
                    break
                j += 1

        try:
            p.rename(target)
            logs.append(f"[OK] {p.name} → {target.name}")
            renamed_count += 1
        except Exception as e:
            logs.append(f"[ERR] Не удалось переименовать {p.name}: {e}")
            skipped_count += 1

    summary = f"\nИтого: переименовано {renamed_count}, пропущено {skipped_count}."
    logs.append(summary)
    return "\n".join(logs)


# =======================================
# 7. GRADIO UI
# =======================================

with gr.Blocks() as demo:
    gr.Markdown(
        """
        # Qwen2.5-VL: автогенерация имён + ручная правка

        1. Выбери папку или файлы через проводник.
        2. Укажи, обрабатывать ли картинки и/или видео.
        3. Выбери язык, на котором будут описания и имена.
        4. При выборе папки/файлов превью и имена подгрузятся автоматически.
        5. Отредактируй имена под превью, если нужно.
        6. Нажми **Переименовать файлы**.
        """
    )

    with gr.Row():
        file_explorer = gr.FileExplorer(
            label="Выбор папки или файлов (локальная машина)",
            glob="**/*",
            root_dir=".",
            file_count="multiple",
            height=250,
        )

    with gr.Row():
        do_images_chk = gr.Checkbox(
            label="Картинки (.jpg, .png, .webp, .bmp)",
            value=True,
        )
        do_videos_chk = gr.Checkbox(
            label="Видео (.mp4, .mov, .mkv, .avi)",
            value=False,
        )
        language_dd = gr.Dropdown(
            label="Язык имён",
            choices=[("Русский", "ru"), ("English", "en")],
            value="ru",
        )

    scan_btn = gr.Button("🔍 Пересканировать")

    gr.Markdown("## Файлы")

    image_slots: List[gr.Image] = []
    name_slots: List[gr.Textbox] = []

    for i in range(MAX_ITEMS):
        with gr.Row():
            img = gr.Image(
                label=f"#{i+1}",
                interactive=False,
                visible=False,
                height=160,
                type="numpy",  # numpy-массивы
            )
            txt = gr.Textbox(
                label="Новое имя (без расширения)",
                lines=1,
                visible=False,
            )
        image_slots.append(img)
        name_slots.append(txt)

    state_meta = gr.State([])

    rename_btn = gr.Button("✏️ Переименовать файлы")
    log_output = gr.Markdown(label="Лог")

    analyze_outputs = image_slots + name_slots + [state_meta, log_output]

    file_explorer.change(
        fn=analyze_media_ui,
        inputs=[file_explorer, do_images_chk, do_videos_chk, language_dd],
        outputs=analyze_outputs,
    )

    scan_btn.click(
        fn=analyze_media_ui,
        inputs=[file_explorer, do_images_chk, do_videos_chk, language_dd],
        outputs=analyze_outputs,
    )

    rename_btn.click(
        fn=rename_from_state,
        inputs=[state_meta] + name_slots,
        outputs=[log_output],
    )

if __name__ == "__main__":
    demo.launch(server_name="0.0.0.0", server_port=7860, share=False)
