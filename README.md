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

Week 2: Model Comparison and Evaluation

1. Model Comparison Using 5-Fold Cross-Validation

Four machine learning models were evaluated using 5-fold cross-validation.

Model| Accuracy
Logistic Regression| 95.34%
K-Nearest Neighbors (KNN)| 98.33%
Support Vector Machine (SVM)| 98.61%
Random Forest| 97.36%

Best Model: SVM achieved the highest cross-validation accuracy of 98.61%.

2. Feature Scaling Comparison

SVM Model| Accuracy
Without Scaling| 98.61%
With StandardScaler| 97.77%

The unscaled SVM performed better, so it was selected as the final model.

3. Final Model Evaluation

- Model: Support Vector Machine (SVM)
- Dataset: Scikit-learn Handwritten Digits Dataset
- Test Accuracy: 98.61%
- Correct Predictions: 355
- Incorrect Predictions: 5

4. Confusion Matrix and Misclassified Images

The model made only 5 incorrect predictions out of 360 test images.

Some confused digit pairs included:

- 5 predicted as 6
- 7 predicted as 9
- 8 predicted as 9
- 9 predicted as 5 or 7

These errors may be due to similarities in digit shapes and variations in handwriting styles.

5. MNIST Dataset - 28×28 Image Classification

The SVM model was also trained and evaluated on the MNIST handwritten digit dataset.

- Dataset: MNIST
- Image Size: 28 × 28 pixels
- Selected Samples: 10,000
- Training Samples: 8,000
- Testing Samples: 2,000
- Model: Support Vector Machine (SVM)
- Test Accuracy: 95.7%

6. Model Saving and Verification

The trained MNIST model was saved using Joblib.

Model File: "digit_model.joblib"

The saved model was successfully loaded and tested. Its predictions matched the actual labels for all five sample images.

Conclusion

SVM achieved the highest cross-validation accuracy among the four evaluated models. It achieved 98.61% accuracy on the 8×8 handwritten digits dataset and 95.7% accuracy on the MNIST dataset, demonstrating effective handwritten digit classification.
