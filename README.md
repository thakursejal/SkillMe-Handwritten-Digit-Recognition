# SkillMe-Handwritten-Digit-Recognition
Handwritten Digit Recognition using KNN and Scikit-learn | SkillMe ML Internship Week 1
Handwritten Digit Recognition using KNN

Project Overview

This project focuses on building a handwritten digit recognition system using Machine Learning and Python. It uses the K-Nearest Neighbours (KNN) algorithm from Scikit-learn to classify handwritten digits from 0 to 9.

Dataset

- Dataset: Scikit-learn Handwritten Digits Dataset
- Total Images: 1,797
- Image Size: 8 × 8 pixels
- Classes: 0–9
- Training Data: 80%
- Testing Data: 20%

Technologies Used

- Python
- NumPy
- Pandas
- Matplotlib
- Scikit-learn
- Google Colab

Model

K-Nearest Neighbours (KNN) classifier.

Different values of K were tested:

- K = 1
- K = 3
- K = 5
- K = 9

Model Performance

K Value| Test Accuracy
1| 97.78%
3| 98.33%
5| 98.61%
9| 98.06%

Best Result: K = 5 with 98.61% test accuracy.

Project Workflow

1. Loaded the handwritten digits dataset.
2. Visualised sample digit images.
3. Separated features and labels.
4. Split the dataset into training and testing sets.
5. Trained the KNN classifier.
6. Compared different K values.
7. Evaluated model accuracy.
8. Visualised predicted and actual digit labels.

Conclusion

The KNN classifier successfully recognised handwritten digits with a best test accuracy of 98.61%. This project demonstrates the basic Machine Learning workflow, including data loading, preprocessing, model training, evaluation and visualisation.

Internship

SkillMe – Machine Learning Internship
Week 1: Your First Image Classifier with scikit-learn
