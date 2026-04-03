# 🚆 Train Journey Time Prediction System

A machine learning-based system that predicts train journey time between two stations using distance and number of stops.

---

## 📌 Project Overview

This project builds an end-to-end pipeline that:

1. Takes source and destination stations as input  
2. Finds valid train routes between them  
3. Calculates distance and number of stops  
4. Uses a trained machine learning model to predict journey time  

---

## 🧠 Problem Statement

Estimating train journey time manually is difficult due to multiple factors like route length and number of stops.  
This project solves the problem by using historical railway data and machine learning models.

---

## ⚙️ Features

- 🔍 Route finding between stations
- 📏 Distance and stop calculation
- 🤖 Machine learning prediction
- ⚡ Fast and efficient processing
- 🧩 Modular code structure

---

## 🛠️ Tech Stack

- Python  
- Pandas  
- NumPy  
- Scikit-learn  
- XGBoost / CatBoost  
- Matplotlib / Seaborn  

---

## 📊 Machine Learning Models Used

- Random Forest (Best performing)  
- XGBoost  
- CatBoost  

### 📈 Model Performance

- **R² Score:** 0.85  
- **RMSE:** ~120 minutes  

---

## 📁 Journey_time_prediction Structure
Journey_time_prediction/
│
├── data_loader.py # Load dataset
├── preprocessing.py # Data cleaning & feature engineering
├── train_model.py # Model training
├── route_finder.py # Route logic (station to station)
├── predictor.py # Prediction logic
├── main.py # Main execution file
├── model.pkl # Saved ML model

---

## 🔄 Workflow

User Input (Station A → Station B)
↓
Route Finder (valid trains)
↓
Feature Extraction (distance, stops)
↓
ML Model Prediction
↓
Estimated Journey Time


---

## 🚀 How to Run

1. Clone the repository

2. Install dependencies

3. Run the project

4. Enter station codes when prompted:

---

## 📌 Example Output

Enter start station: PUNE
Enter end station: LTT
Selected Train: 12220
Distance: 175 km
Stops: 1
Estimated Time: 1 hr 55 min
