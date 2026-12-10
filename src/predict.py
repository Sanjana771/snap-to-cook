import os
import numpy as np

MODEL_PATH = os.path.join("models", "food_classifier.keras")
CLASS_NAMES_PATH = os.path.join("models", "class_names.txt")

def predict_food(processed_image):
    """Use a trained Keras classifier when available; otherwise return a transparent demo fallback."""
    if os.path.exists(MODEL_PATH) and os.path.exists(CLASS_NAMES_PATH):
        try:
            from tensorflow import keras
            model = keras.models.load_model(MODEL_PATH)
            probs = model.predict(processed_image, verbose=0)[0]
            idx = int(np.argmax(probs))
            with open(CLASS_NAMES_PATH, encoding="utf-8") as f:
                classes = [line.strip() for line in f if line.strip()]
            label = classes[idx] if idx < len(classes) else "Unknown food"
            ingredients = ingredients_for(label)
            return label, f"{float(probs[idx])*100:.1f}% (trained model)", ingredients
        except Exception as e:
            return "Demo recipe suggestion", f"Unavailable ({e})", ingredients_for("Demo recipe suggestion")
    # No trained weights are included in the starter project.
    return "Demo recipe suggestion", "Not available — train the CNN first", ingredients_for("Demo recipe suggestion")

def ingredients_for(label):
    lookup = {
        "pizza": ["pizza base", "tomato sauce", "cheese", "vegetables", "herbs"],
        "pasta": ["pasta", "tomatoes", "garlic", "olive oil", "herbs"],
        "biryani": ["rice", "onion", "tomato", "spices", "herbs"],
        "demo recipe suggestion": ["main food item", "onion", "tomato", "oil", "salt", "spices"],
    }
    return lookup.get(label.lower(), lookup["demo recipe suggestion"])
