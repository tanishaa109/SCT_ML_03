# Cats vs Dogs Image Classification using SVM

## Overview

This project implements a Support Vector Machine (SVM) classifier to distinguish between images of cats and dogs.

The images are converted into grayscale, resized, flattened into feature vectors, and then used to train a Linear SVM model.

---

## Objective

To classify images of cats and dogs using Machine Learning and Support Vector Machines (SVM).

---

## Dataset

Dataset: Microsoft PetImages Dataset

Structure:

dataset/
└── PetImages/
    ├── Cat/
    └── Dog/

For faster training:

- 500 Cat images
- 500 Dog images

Total Images Used: 1000

---

## Technologies Used

- Python
- OpenCV
- NumPy
- Scikit-Learn
- Support Vector Machine (SVM)

---

## Installation

Install dependencies:

```bash
pip install -r requirements.txt
```

or

```bash
pip install numpy opencv-python scikit-learn matplotlib
```

## Training

```bash
python train.py
```

Example Output:

```text
Total Images Loaded: 1000
Training SVM...
Training Accuracy: 95.00%
Model trained successfully!
```

## Prediction

```bash
python predict.py
```

Example:

```text
Enter image path:
dataset/PetImages/Cat/1.jpg
```

Output:

```text
Prediction: Cat 🐱
```

## Project Structure

```text
SCT_ML_03/
│
├── dataset/
│   └── PetImages/
│
├── model/
│   └── svm_model.pkl
│
├── train.py
├── predict.py
├── requirements.txt
└── README.md
```

## Features

- Image preprocessing
- SVM classification
- Model saving using Pickle
- User input prediction
- Fast training

## Future Improvements

- Train on full dataset
- Add test accuracy
- Build GUI
- Use CNN and Deep Learning

## Author

Tanisha Sharma

B.Tech CSE (AI)

SkillCraft Technology Internship

Task 03 - Cats vs Dogs Classification using SVM