# ==========================================
# Home Page
# ==========================================

import streamlit as st


def home_page():

    # ==========================================
    # Hero Section
    # ==========================================

    left, right = st.columns([1.1, 1])

    with left:

        st.markdown("""
        <h1 style='font-size:48px;color:#4E3D31;margin-bottom:0px;'>

        Find Your Home's
        True Worth

        </h1>
        """, unsafe_allow_html=True)

        st.markdown("""
        <p style='font-size:19px;color:#666;'>

        Predict residential property prices using an advanced
        <b>XGBoost Machine Learning model</b> trained on the
        Ames Housing Dataset.

        </p>
        """, unsafe_allow_html=True)

        st.write("")

        st.success("✔ Accurate Price Estimation")

        st.success("✔ Explainable AI using SHAP")

        st.success("✔ Production Ready Pipeline")

        st.write("")

        st.button(
            "🔮 Start Predicting",
            use_container_width=True
        )

    with right:

        st.image(
            "assets/house_banner.png",
            use_container_width=True
        )

    st.write("")
    st.write("")

    # ==========================================
    # Statistics
    # ==========================================

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.metric(
            "🏠 Houses",
            "1,460"
        )

    with c2:
        st.metric(
            "📊 Features",
            "80"
        )

    with c3:
        st.metric(
            "🤖 Best Model",
            "XGBoost"
        )

    with c4:
        st.metric(
            "🎯 R² Score",
            "93.1%"
        )

    st.write("")
    st.write("")

    # ==========================================
    # Overview
    # ==========================================

    st.subheader("🏡 Project Overview")

    st.write("""
HomeWorth AI is an end-to-end Machine Learning Regression application that estimates residential property prices based on structural, locational and quality-related features.

The project demonstrates a complete supervised learning workflow including preprocessing, feature engineering, model comparison, hyperparameter tuning, cross-validation and explainable AI.
""")

    st.write("")

    # ==========================================
    # Features
    # ==========================================

    st.subheader("✨ Why Choose HomeWorth AI?")

    col1, col2, col3 = st.columns(3)

    with col1:

        st.info("""
### ⚡ Fast

Instant house price prediction
using Machine Learning.
""")

    with col2:

        st.info("""
### 🎯 Accurate

Built using the best-performing
XGBoost Regression model.
""")

    with col3:

        st.info("""
### 🔍 Explainable

Model predictions are supported
with SHAP explanations.
""")

    st.write("")
    st.write("")

    # ==========================================
    # Workflow
    # ==========================================

    st.subheader("⚙ Machine Learning Workflow")

    st.markdown("""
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
""")
    
    st.write("")
    st.write("")

    # ==========================================
    # Technologies
    # ==========================================

    st.subheader("🛠 Technology Stack")

    t1, t2, t3, t4, t5 = st.columns(5)

    t1.metric("Python", "🐍")
    t2.metric("Pandas", "📊")
    t3.metric("Scikit", "🤖")
    t4.metric("XGBoost", "⚡")
    t5.metric("Streamlit", "🎨")

    st.write("")
    st.write("")

    st.success(
        "👉 Navigate to the Prediction page to estimate the market value of any residential property."
    )