# ==========================================
# About Page
# ==========================================

import streamlit as st


def about_page():

    st.title("ℹ️ About HomeWorth AI")

    st.write("""
HomeWorth AI is an end-to-end Machine Learning web application designed
to estimate residential property prices using advanced regression models.
The project demonstrates the complete workflow of a real-world data science
solution, from preprocessing to deployment.
""")

    st.divider()

    # ==========================================
    # Project Overview
    # ==========================================

    st.subheader("🏡 Project Overview")

    st.info("""
HomeWorth AI predicts house prices based on property characteristics such as
location, quality, living area, construction year, garage capacity and many
other important features.

The application is built to demonstrate how Machine Learning can assist
buyers, sellers and real estate professionals in estimating property values.
""")

    st.write("")

    # ==========================================
    # Problem Statement
    # ==========================================

    st.subheader("🎯 Problem Statement")

    st.write("""
Accurately estimating house prices is challenging because property values
depend on many different factors.

The objective of this project is to build a Machine Learning model capable
of learning these relationships and providing fast and reliable price
predictions through an interactive web application.
""")

    st.write("")

    # ==========================================
    # Dataset
    # ==========================================

    st.subheader("📊 Dataset Information")

    c1, c2, c3 = st.columns(3)

    c1.metric("Dataset", "Ames Housing")
    c2.metric("Rows", "1,460")
    c3.metric("Features", "80")

    st.success("""
The Ames Housing Dataset contains detailed information about residential
properties including structural characteristics, quality ratings,
neighborhood information and final selling prices.
""")

    st.write("")

    # ==========================================
    # ML Workflow
    # ==========================================

    st.subheader("⚙️ Machine Learning Workflow")

    st.code("""
Data Collection
      │
      ▼
Data Cleaning
      │
      ▼
Feature Engineering
      │
      ▼
Encoding
      │
      ▼
Train/Test Split
      │
      ▼
Model Training
      │
      ▼
Hyperparameter Tuning
      │
      ▼
Model Evaluation
      │
      ▼
Deployment with Streamlit
""")

    st.write("")

    # ==========================================
    # Technologies
    # ==========================================

    st.subheader("🛠️ Technology Stack")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.success("""
### Programming

- Python
- NumPy
- Pandas
""")

    with col2:
        st.success("""
### Machine Learning

- Scikit-learn
- XGBoost
- Joblib
""")

    with col3:
        st.success("""
### Deployment

- Streamlit
- GitHub
- Streamlit Cloud
""")

    st.write("")

    # ==========================================
    # Model Information
    # ==========================================

    st.subheader("🤖 Model Information")

    m1, m2, m3 = st.columns(3)

    m1.metric("Algorithm", "XGBoost")
    m2.metric("Task", "Regression")
    m3.metric("Performance", "R² = 93.1%")

    st.info("""
Several regression algorithms were evaluated, and XGBoost delivered the
highest predictive accuracy, making it the final model for deployment.
""")

    st.write("")

    # ==========================================
    # Key Features
    # ==========================================

    st.subheader("✨ Key Features")

    st.markdown("""
- 🏠 Interactive House Price Prediction
- 📊 Dataset Insights
- ⚡ Fast Real-Time Predictions
- 🎯 High Accuracy Regression Model
- 📱 Responsive Streamlit Interface
- ☁️ Cloud Deployment Ready
""")

    st.write("")

    # ==========================================
    # Future Improvements
    # ==========================================

    st.subheader("🚀 Future Enhancements")

    st.markdown("""
- Add interactive visualizations
- Display feature importance charts
- Support multiple prediction models
- Integrate SHAP Explainable AI
- Deploy REST API
- Connect to live real estate datasets
""")

    st.write("")

    # ==========================================
    # Developer
    # ==========================================

    st.subheader("👩‍💻 Developer")

    st.success("""
**Paree Sojitra**

AI / Machine Learning & Data Science Enthusiast

Focused on building practical Machine Learning applications,
interactive dashboards and end-to-end deployment projects.
""")

    st.write("")

    # ==========================================
    # Project Summary
    # ==========================================

    st.subheader("📌 Project Summary")

    st.info("""
HomeWorth AI is a portfolio-ready Machine Learning project that combines
data preprocessing, feature engineering, model training, evaluation and
deployment into one complete application.

It demonstrates practical implementation of regression techniques and
provides an intuitive interface for estimating residential property prices.
""")