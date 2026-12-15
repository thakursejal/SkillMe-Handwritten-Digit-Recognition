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

🚀 VisionAI – Local Computer Vision & Multi-Modal Intelligence Studio

A Machine Learning project series | SkillMe Internship | Week 3

✨ Week 3: Handwritten Digit Recognition Web App

Introducing VisionAI, an interactive web application that recognizes handwritten digits using a trained Support Vector Machine (SVM) model.

Draw a digit on the sketchpad or upload an image, and VisionAI predicts the most likely digits with confidence scores!

🌐 Live Demo

🚀 "Try VisionAI – Live Application" (https://huggingface.co/spaces/Thakur-sejal18/visionai-digit-recognition)

💡 Key Features

- ✍️ Interactive handwritten digit drawing.
- 🖼️ Upload handwritten digit images.
- 🎯 Top 3 predictions with confidence scores.
- 🔍 Image preprocessing and normalization.
- 📐 Automatic resizing to 28 × 28 pixels.
- ⚠️ Friendly handling of empty and invalid inputs.
- ⚡ Trained SVM model loaded once at application startup.

🛠️ Tech Stack

Technology| Purpose
Python| Core programming
Scikit-learn| SVM model
Gradio| Interactive web interface
NumPy| Numerical operations
Pillow| Image processing
Joblib| Model loading
Hugging Face Spaces| Application deployment

📊 Handwritten Digit Testing Results

Tested the application using 13 handwritten digit samples.

Actual Digit| Predicted Digit| Confidence
0| 0| 83%
1| 1| 37%
2| 2| 95%
2| 2| 59%
3| 3| 100%
3| 3| 72%
4| 4| 50%
5| 5| 31%
6| 6| 80%
8| 3| 49%
8| 8| 97%
9| 9| 39%
9| 9| 33%

Observed sample accuracy: 92.31% (12/13 correct predictions).

Note: This is a small handwritten-sample evaluation, not the model's general test accuracy. Confidence scores represent the model's predicted probabilities.

🧠 What I Learned

- Integrating a trained ML model into a web application.
- Building interactive interfaces using Gradio.
- Preprocessing real handwritten images.
- Displaying multiple predictions with confidence scores.
- Handling application errors.
- Deploying an ML application using Hugging Face Spaces.

📁 Project Files

- "week1_digits.ipynb" – KNN implementation.
- "week2_model_comparison.ipynb" – ML model comparison.
- "week3_gradio_digit_app.ipynb" – Gradio application development.
- "app.py" – Main application.
- "requirements.txt" – Project dependencies.
- "digit_model.joblib" – Trained MNIST model.

🔗 Project Links

- 🌐 Live Demo: https://huggingface.co/spaces/Thakur-sejal18/visionai-digit-recognition
- 💻 GitHub Repository: https://github.com/thakursejal/SkillMe-Handwritten-Digit-Recognition

---

Status: Week 3 Completed | VisionAI successfully deployed! 🎉

Learning, building, experimenting, and deploying – one week at a time.
