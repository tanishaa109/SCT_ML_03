import cv2
import pickle

IMG_SIZE = 32

with open("model/svm_model.pkl", "rb") as f:
    model = pickle.load(f)

img_path = input("Enter image path: ")

img = cv2.imread(img_path, cv2.IMREAD_GRAYSCALE)

if img is None:
    print("Invalid image path!")
    exit()

img = cv2.resize(img, (IMG_SIZE, IMG_SIZE))

img = img.flatten().reshape(1, -1)

prediction = model.predict(img)

if prediction[0] == 0:
    print("Prediction: Cat 🐱")
else:
    print("Prediction: Dog 🐶")