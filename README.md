# Snap to Cook: AI Transforms Food Images Into Recipes

A Python application prototype based on the supplied project report. It accepts a food image, preprocesses it, provides a food/ingredient suggestion, generates structured recipe instructions and can convert the recipe to speech.

## Features
- JPG/PNG image upload and display
- Image resizing and normalization with Pillow/NumPy (OpenCV can be added)
- Optional CNN classifier using TensorFlow/Keras
- Recipe text generation module (starter template; replace with trained NLP/Transformer model)
- gTTS audio generation
- Streamlit interface suitable for local demonstration and Streamlit Community Cloud deployment

## Important model limitation
This repository does **not** contain a trained CNN, labelled dataset, or trained Transformer weights. Without these, the application displays a clearly labelled demo suggestion rather than claiming real food recognition. Train the classifier with your own permitted labelled dataset before reporting model accuracy.

## Run locally (Windows)
1. Install Python 3.10 or 3.11.
2. Open Command Prompt in this project folder.
3. Create an environment:
   ```bash
   python -m venv .venv
   .venv\\Scripts\\activate
   ```
4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
5. Start the app:
   ```bash
   streamlit run app.py
   ```

## Train the CNN (optional)
Prepare a labelled dataset in `dataset/train/<class_name>/` and `dataset/validation/<class_name>/`. Then install a compatible TensorFlow version and run:
```bash
python models/train_model.py
```
The generated model files are ignored by Git because trained weights and datasets can be large. Keep your dataset license and attribution with your local copy.

## GitHub upload
Create a new empty GitHub repository. In this folder run:
```bash
git init
git add .
git commit -m "Initial Snap to Cook project"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
git push -u origin main
```
Replace the remote URL with your own repository URL.

## Deploy on Streamlit Community Cloud
Push the project to GitHub, sign in to Streamlit Community Cloud, choose **New app**, select your repository, branch `main`, and main file `app.py`, then deploy.

## Report-aligned workflow
Food image → image preprocessing → CNN food classification/ingredient suggestion → recipe text → text-to-speech.

The supplied report names CNN, NLP/Transformer approaches, OpenCV, Tkinter, gTTS and Pygame. This starter uses Streamlit for an easier web demonstration while retaining the core workflow. The NLP and classifier are starter modules until trained models/data are supplied.
