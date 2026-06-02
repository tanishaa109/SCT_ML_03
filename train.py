import os
import cv2
import numpy as np
from sklearn import svm
import pickle

DATASET_PATH = "dataset/PetImages"
IMG_SIZE = 32

X = []
y = []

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

print(f"Total Images Loaded: {len(X)}")

X = np.array(X)
y = np.array(y)

print("Training SVM...")

model = svm.LinearSVC(max_iter=5000)

model.fit(X, y)

os.makedirs("model", exist_ok=True)

with open("model/svm_model.pkl", "wb") as f:
    pickle.dump(model, f)

print("Model trained successfully!")