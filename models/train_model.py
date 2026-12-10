"""Train a basic CNN classifier using a folder-per-class image dataset.

Expected structure:
dataset/
  train/
    pizza/*.jpg
    pasta/*.jpg
  validation/
    pizza/*.jpg
    pasta/*.jpg

Run: python models/train_model.py
Training requires TensorFlow and a labelled dataset. No dataset or trained weights are bundled.
"""
import os
from tensorflow import keras
from tensorflow.keras import layers

DATA = "dataset"
IMG_SIZE = (224, 224)
BATCH = 32

train = keras.utils.image_dataset_from_directory(
    os.path.join(DATA, "train"), image_size=IMG_SIZE, batch_size=BATCH
)
valid = keras.utils.image_dataset_from_directory(
    os.path.join(DATA, "validation"), image_size=IMG_SIZE, batch_size=BATCH
)
class_names = train.class_names
os.makedirs("models", exist_ok=True)
with open("models/class_names.txt", "w", encoding="utf-8") as f:
    f.write("\\n".join(class_names))

model = keras.Sequential([
    layers.Input(shape=(224, 224, 3)),
    layers.Rescaling(1./255),
    layers.RandomFlip("horizontal"),
    layers.RandomRotation(0.08),
    layers.Conv2D(32, 3, activation="relu"), layers.MaxPooling2D(),
    layers.Conv2D(64, 3, activation="relu"), layers.MaxPooling2D(),
    layers.Conv2D(128, 3, activation="relu"), layers.MaxPooling2D(),
    layers.GlobalAveragePooling2D(),
    layers.Dropout(0.3),
    layers.Dense(len(class_names), activation="softmax")
])
model.compile(optimizer="adam", loss="sparse_categorical_crossentropy", metrics=["accuracy"])
model.fit(train, validation_data=valid, epochs=10)
model.save("models/food_classifier.keras")
print("Saved models/food_classifier.keras")
