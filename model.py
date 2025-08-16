# train_emnist_uppercase.py
import numpy as np
import tensorflow as tf
from tensorflow.keras import layers, models
from tensorflow.keras.utils import to_categorical
import tensorflow_datasets as tfds

# 1. Load EMNIST dataset (ByClass includes uppercase + lowercase)
(ds_train, ds_test), ds_info = tfds.load(
    'emnist/byclass',
    split=['train', 'test'],
    shuffle_files=True,
    as_supervised=True,
    with_info=True
)

# Mapping: EMNIST 'byclass' labels have 62 classes (0–61), uppercase A–Z are 10–35.
UPPER_START, UPPER_END = 10, 36  # inclusive start, exclusive end
NUM_CLASSES = 26

def filter_uppercase(dataset):
    # Keep only samples with labels in the uppercase range
    return dataset.filter(lambda img, label: tf.math.logical_and(label >= UPPER_START, label < UPPER_END))

def preprocess(img, label):
    img = tf.image.convert_image_dtype(img, tf.float32)
    img = tf.image.resize(img, [28, 28])
    # Rotate & flip to match usual orientation
    img = tf.image.transpose(img)
    img = tf.image.flip_left_right(img)
    label = label - UPPER_START  # shift labels so A=0, B=1, ...
    return img, label

train_upper = filter_uppercase(ds_train).map(preprocess).batch(128).prefetch(tf.data.AUTOTUNE)
test_upper = filter_uppercase(ds_test).map(preprocess).batch(128).prefetch(tf.data.AUTOTUNE)

# 2. Build CNN model
model = models.Sequential([
    layers.Input(shape=(28, 28, 1)),
    layers.Conv2D(32, (3, 3), activation='relu'),
    layers.MaxPooling2D((2, 2)),
    layers.Conv2D(64, (3, 3), activation='relu'),
    layers.MaxPooling2D((2, 2)),
    layers.Flatten(),
    layers.Dense(128, activation='relu'),
    layers.Dense(NUM_CLASSES, activation='softmax')
])

model.compile(optimizer='adam',
              loss='sparse_categorical_crossentropy',
              metrics=['accuracy'])

# 3. Train
model.fit(train_upper, validation_data=test_upper, epochs=5)

# 4. Save
model.save("emnist_uppercase_model.h5")
print("Model saved as emnist_uppercase_model.h5")
