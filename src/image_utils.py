import numpy as np
from PIL import Image, ImageEnhance

IMAGE_SIZE = (224, 224)

def preprocess_image(image: Image.Image) -> np.ndarray:
    """Resize and normalize an image for a CNN input."""
    image = image.convert("RGB").resize(IMAGE_SIZE)
    image = ImageEnhance.Contrast(image).enhance(1.05)
    arr = np.asarray(image, dtype=np.float32) / 255.0
    return np.expand_dims(arr, axis=0)
