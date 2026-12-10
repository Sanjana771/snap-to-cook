import streamlit as st
from PIL import Image
from src.image_utils import preprocess_image
from src.predict import predict_food
from src.recipe_generator import generate_recipe
from src.speech import make_audio

st.set_page_config(page_title="Snap to Cook", page_icon="🍲", layout="wide")
st.title("🍲 Snap to Cook")
st.caption("AI-assisted food image recognition, recipe generation and voice instructions")

with st.sidebar:
    st.header("About")
    st.write("Upload a food photo to identify a likely dish, review suggested ingredients, generate a recipe and listen to the instructions.")
    st.info("The included starter runs without pretrained project weights. Train the CNN with your own labelled dataset to enable learned predictions.")

uploaded = st.file_uploader("Upload a food image", type=["jpg", "jpeg", "png"])
if uploaded:
    try:
        image = Image.open(uploaded).convert("RGB")
        left, right = st.columns([1, 1])
        with left:
            st.image(image, caption="Uploaded food image", use_container_width=True)
        with st.spinner("Analysing image..."):
            processed = preprocess_image(image)
            label, confidence, ingredients = predict_food(processed)
        with right:
            st.subheader("Image analysis")
            st.write(f"**Suggested dish:** {label}")
            st.write(f"**Model confidence:** {confidence}")
            st.write("**Suggested ingredients:**")
            st.write(", ".join(ingredients))
            st.caption("If no trained model is installed, the app uses a clearly labelled starter suggestion. Verify ingredients before cooking.")
        st.divider()
        st.subheader("Generated recipe")
        recipe = generate_recipe(label, ingredients)
        st.markdown(f"**{recipe['title']}**")
        st.write(f"Estimated cooking time: {recipe['time']}")
        st.write("**Ingredients**")
        for item in recipe["ingredients"]:
            st.write(f"- {item}")
        st.write("**Preparation steps**")
        for i, step in enumerate(recipe["steps"], 1):
            st.write(f"{i}. {step}")
        if st.button("🔊 Generate voice instructions"):
            with st.spinner("Creating audio..."):
                audio_path = make_audio(recipe)
            if audio_path:
                with open(audio_path, "rb") as f:
                    st.audio(f.read(), format="audio/mp3")
            else:
                st.warning("Audio could not be created. Check your internet connection and gTTS installation.")
    except Exception as exc:
        st.error(f"Could not process this image: {exc}")
else:
    st.info("Choose a JPG or PNG image to get started.")
