# 🐱🐶 Cats vs Dogs Image Classification using SVM

## 📌 Overview

This project implements a Support Vector Machine (SVM) classifier to distinguish between images of cats and dogs.

Images are preprocessed by converting them to grayscale, resizing them, and flattening them into feature vectors. These feature vectors are then used to train an SVM model.

---

## 🎯 Objective

Build an image classification model that can predict whether a given image contains a cat or a dog using Machine Learning.

---

## 📂 Dataset

Dataset Used: Microsoft PetImages Dataset

Dataset Structure:

```text
dataset/
└── PetImages/
    ├── Cat/
    └── Dog/
```

The dataset contains thousands of cat and dog images.

For faster training, this project uses:

- 500 Cat images
- 500 Dog images

Total Training Images: 1000

---

## 🛠 Technologies Used

- Python
- OpenCV
- NumPy
- Scikit-Learn
- Support Vector Machine (SVM)

---

## 📁 Project Structure

```text
SCT_ML_03/
│
├── dataset/
│   └── PetImages/
│       ├── Cat/
│       └── Dog/
│
├── model/
│   └── svm_model.pkl
│
├── train.py
├── predict.py
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

Install the required libraries:

```bash
pip install -r requirements.txt
```

Or

```bash
pip install numpy opencv-python scikit-learn matplotlib
```

---

## 🚀 Training the Model

Run:

```bash
python train.py
```

Example Output:

```text
Total Images Loaded: 1000
Training SVM...
Model trained successfully!
```

The trained model will be saved as:

```text
model/svm_model.pkl
```

---

## 🔮 Making Predictions

Run:

```bash
python predict.py
```

Enter the image path when prompted:

```text
Enter image path:
dataset/PetImages/Cat/1.jpg
```

Example Output:

```text
Cat 🐱
```

or

```text
Dog 🐶
```

---

## 🧠 How It Works

1. Load cat and dog images.
2. Convert images to grayscale.
3. Resize images to 32×32 pixels.
4. Flatten images into numerical feature vectors.
5. Train a Linear SVM classifier.
6. Save the trained model.
7. Predict the class of new images.

---

## 📈 Features

- Image preprocessing
- SVM-based classification
- Model saving using Pickle
- User input prediction system
- Fast training using reduced dataset size

---

## 🔮 Future Improvements

- Use the full dataset for better accuracy.
- Add train-test split and accuracy evaluation.
- Implement image upload GUI.
- Upgrade to CNN/Deep Learning models.

---

## 👩‍💻 Author

Tanisha Sharma

B.Tech CSE (AI)

SkillCraft Technology Machine Learning Internship

Task 03 - Cats vs Dogs Image Classification using SVM