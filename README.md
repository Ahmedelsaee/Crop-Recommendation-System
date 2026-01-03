# Crop Recommendation System

This project aims build a simple **crop recommendation system** using supervised machine learning and feature selection.
- Working with four essential soil attributes: nitrogen, phosphorus, potassium, and pH. 
- You’ll face a realistic constraint: the farmer can afford to measure only one. 
- The aim is to identify which single feature best predicts the right crop and then train a lightweight classifier to make that recommendation reliably.

The system is built as a complete end-to-end ML application, including:

- Data preprocessing.
- Feature Selection.
- Model training and evaluation.
- Deployment using Flask REST API.

## Overview
1) The notebook includes:
- Data loading and preprocessing. 
- Data Analysis and Exploratory.   
- Model training.   
- Model evaluation and performance metrics. 
2) Backend: 
- **Flask API** serving a trained ML model. 
3) Frontend: 
- **Streamlit GUI** for interactive user input.


## Features
- Build a crop recommendation system based on single selected feature from features:
  - Nitrogen (N).
  - Phosphorus (P).
  - Potassium (K).
  - pH.

- Returns the recommended crop based on single selected feature.
- User-friendly interactive GUI.

## Feature Selection

Three feature selection techniques were applied to identify the most influential soil attribute: ANOVA F-test, Mutual Information, and Random Forest Feature Importance.
1) ANOVA F-test:
- Potassium (K) achieved the highest F-score, indicating the strongest statistical separation between crop classes.
2) Mutual Information:
- K showed the highest mutual information score, meaning it provides the most information about the target crop.
3) Random Forest Importance:
- K ranked as the most important feature in the trained model, contributing the most to prediction performance

## Model Details
- **Libraries:** Numpy, pandas, Matplotlib, Seaborn, Sklearn, mlflow.
- **Metrics:**  Accuracy, precision, recall, f1-score, confusion matrix.
- **Selected Model:** RandomForestClassifier
- **Training Accuracy:** ~ 34%
- **Testing Accuracy:** ~ 31%
- **Precision:** 0.26
- **Recall:** 0.32
- **F1 score:** 0.26

 ### Note:
 - The main goal of this project is feature selection, not achieving high accuracy.
 - The objective is to identify the most important single soil feature that has the strongest impact on crop prediction.

