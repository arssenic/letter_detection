# predict_mouse_letters.py
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.image import img_to_array
from PIL import Image

# Config
CSV_PATH = "mouse_velocities.csv"
MODEL_PATH = "emnist_uppercase_model.h5"
SEGMENTS_DIR = "segments_ml"
os.makedirs(SEGMENTS_DIR, exist_ok=True)

# Load CSV
df = pd.read_csv(CSV_PATH, parse_dates=["timestamp"])
df["pos_x"] = df["velocity_x"].cumsum()
df["pos_y"] = df["velocity_y"].cumsum()

# Detect pauses
speed = np.sqrt(df["velocity_x"]**2 + df["velocity_y"]**2)
boundaries = speed < 0.5
segments = []
start = 0
for i in range(1, len(boundaries)):
    if boundaries[i] and not boundaries[i-1]:
        end = i
        if end - start > 20:
            segments.append((start, end))
        start = i

# Save each segment as image
segment_images = []
for idx, (s, e) in enumerate(segments):
    seg = df.iloc[s:e]
    plt.figure(figsize=(1, 1))
    plt.plot(seg["pos_x"], seg["pos_y"], color="black")
    plt.axis("off")
    img_path = os.path.join(SEGMENTS_DIR, f"seg_{idx}.png")
    plt.savefig(img_path, dpi=28, bbox_inches="tight", pad_inches=0)
    plt.close()
    img = Image.open(img_path).convert("L").resize((28, 28))
    img_array = img_to_array(img) / 255.0
    segment_images.append(img_array)

segment_images = np.array(segment_images)

# Load model and predict
model = load_model(MODEL_PATH)
predictions = model.predict(segment_images)
pred_classes = np.argmax(predictions, axis=1)

# Map 0→A, 1→B, ...
letters = [chr(65 + c) for c in pred_classes]
predicted_string = "".join(letters)

print("Predicted string:", predicted_string)
