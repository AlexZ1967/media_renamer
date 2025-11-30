from florence_model import FlorenceModel
from PIL import Image
import logging

logging.basicConfig(level=logging.DEBUG)

m = FlorenceModel()
img_path = "test_media/336.jpg"
print(f"Loading image: {img_path}")
img = Image.open(img_path)
print(f"Image mode/size: {img.mode} {img.size}")

desc = m.describe_image(img)
print(f"Description: {desc}")
