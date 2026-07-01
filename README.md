# 🏡 HomeWorth AI — House Price Prediction Web App

An end-to-end **Machine Learning Regression** web application built with **Streamlit** that predicts residential property prices based on various structural, locational, and quality-related features.

---

## 📌 Project Overview

HomeWorth AI helps estimate house prices by analyzing property characteristics such as:

- 🏠 Neighborhood
- 📐 Living Area
- 🏗️ Construction Quality
- 🚗 Garage Capacity
- 🛁 Bathrooms & Bedrooms
- 📅 Year Built
- ✨ Additional Amenities

The application provides **instant price predictions** through a clean and interactive user interface powered by a trained Machine Learning model.

---

## ✨ Features

- 🏡 Real-time House Price Prediction
- 📊 Interactive Project Insights
- 🤖 Machine Learning Powered
- 🎨 Modern Streamlit Interface
- ⚡ Fast Predictions
- 📱 Responsive Layout

---

## 🛠️ Tech Stack

| Category | Technologies |
|----------|--------------|
| Language | Python |
| Machine Learning | Scikit-learn, XGBoost |
| Data Processing | Pandas, NumPy |
| Deployment | Streamlit |
| Model Storage | Joblib |

---

## 📂 Project Structure

```text
House_Price_Prediction_WebApp/
│
├── assets/
│   ├── house_banner.png
│   └── logo.png
│
├── models/
│   └── house_price_model.pkl
│
├── utils/
│   ├── load_model.py
│   ├── predictor.py
│   └── styles.py
│
├── views/
│   ├── home.py
│   ├── prediction.py
│   ├── insights.py
│   └── about.py
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 🚀 Run Locally

Clone the repository

```bash
git clone https://github.com/PareeSojitra0803/House_Price_Prediction_WebApp.git
cd House_Price_Prediction_WebApp
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
streamlit run app.py
```

---

## 📊 Dataset

- **Dataset:** Ames Housing Dataset
- **Records:** 1,460
- **Features:** 80
- **Target Variable:** SalePrice

---

## 🤖 Machine Learning Workflow

```text
Dataset
   │
   ▼
Data Cleaning
   │
   ▼
Feature Engineering
   │
   ▼
Model Training
   │
   ▼
Hyperparameter Tuning
   │
   ▼
Evaluation
   │
   ▼
Prediction
```

---

## 📈 Model

- Regression Problem
- Best Performing Model: **XGBoost** *(Update if different)*
- Optimized for accurate house price prediction

---

## 🌐 Live Demo

**Streamlit App**

https://house-price-prediction-webapp.streamlit.app

> *(Update this link after deployment if Streamlit assigns a different URL.)*
---

## 👩‍💻 Author

***Paree Sojitra***

AI • Machine Learning • Data Science Enthusiast

---

⭐ If you found this project useful, consider giving it a star!