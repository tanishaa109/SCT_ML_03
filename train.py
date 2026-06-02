import os
import cv2
import numpy as np
import pickle

from sklearn.svm import LinearSVC
from sklearn.metrics import accuracy_score

DATASET_PATH = "dataset/PetImages"
IMG_SIZE = 32

X = []
y = []

print("Loading images...")

for folder in os.listdir(DATASET_PATH):

    folder_path = os.path.join(DATASET_PATH, folder)

    if not os.path.isdir(folder_path):
        continue

    label = 0 if folder == "Cat" else 1

    image_count = 0

    for img_name in os.listdir(folder_path):

        if image_count >= 500:
            break

        try:
            img_path = os.path.join(folder_path, img_name)

            img = cv2.imread(img_path, cv2.IMREAD_GRAYSCALE)

            if img is None:
                continue

            img = cv2.resize(img, (IMG_SIZE, IMG_SIZE))

            X.append(img.flatten())
            y.append(label)

            image_count += 1

        except:
            pass

X = np.array(X)
y = np.array(y)

print(f"Total Images Loaded: {len(X)}")

print("Training SVM...")

model = LinearSVC(max_iter=5000)

model.fit(X, y)

predictions = model.predict(X)

accuracy = accuracy_score(y, predictions)

print(f"Training Accuracy: {accuracy * 100:.2f}%")

os.makedirs("model", exist_ok=True)

with open("model/svm_model.pkl", "wb") as f:
    pickle.dump(model, f)

print("Model trained successfully!")
print("Model saved in model/svm_model.pkl")