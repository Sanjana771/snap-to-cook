import os
import tempfile

def make_audio(recipe):
    try:
        from gtts import gTTS
        text = recipe["title"] + ". Ingredients: " + ", ".join(recipe["ingredients"]) + ". "
        text += "Preparation: " + " ".join(recipe["steps"])
        path = os.path.join(tempfile.gettempdir(), "snap_to_cook_recipe.mp3")
        gTTS(text=text, lang="en").save(path)
        return path
    except Exception:
        return None
