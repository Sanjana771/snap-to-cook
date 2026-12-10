
import numpy as np
from PIL import Image
from functools import lru_cache


@lru_cache(maxsize=1)
def load_classifier():
    from transformers import pipeline
    return pipeline(
        "image-classification",
        model="nateraw/food"
    )


def predict_food(processed_image):
    try:
        arr = np.asarray(processed_image)

        if arr.ndim == 4:
            arr = arr[0]

        if arr.max() <= 1:
            arr = arr * 255

        arr = np.clip(arr, 0, 255).astype("uint8")
        image = Image.fromarray(arr).convert("RGB")

        classifier = load_classifier()
        results = classifier(image, top_k=3)

        best = results[0]
        label = best["label"].replace("_", " ").title()
        confidence = f"{best['score'] * 100:.1f}% (Food-101 model)"

        return label, confidence, ingredients_for(label)

    except Exception as e:
        return "Recognition unavailable", str(e), []


def ingredients_for(label):
    name = label.lower()

    if "cake" in name:
        return ["flour", "sugar", "eggs", "butter", "baking powder"]
    if "pizza" in name:
        return ["pizza base", "tomato sauce", "cheese", "vegetables"]
    if "biryani" in name:
        return ["rice", "onion", "spices", "herbs"]

    return ["Ingredients require separate verification."]
