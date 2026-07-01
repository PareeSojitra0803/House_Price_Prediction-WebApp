# ==========================================
# Insights Page
# ==========================================

import streamlit as st


def insights_page():

    st.title("📊 Project Insights")
    st.write(
        """
Explore the dataset, model performance, workflow, and key findings
behind **HomeWorth AI**.
"""
    )

    st.divider()

    # ==========================================
    # Dataset Overview
    # ==========================================

    st.subheader("🏡 Dataset Overview")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Properties", "1,460")
    c2.metric("Features", "80")
    c3.metric("Target", "SalePrice")
    c4.metric("Missing Values", "Handled ✓")

    st.info("""
The project uses the **Ames Housing Dataset**, one of the most popular
datasets for regression problems. It contains detailed information
about residential properties and their selling prices.
""")

    st.write("")

    # ==========================================
    # Feature Categories
    # ==========================================

    st.subheader("📂 Feature Categories")

    col1, col2 = st.columns(2)

    with col1:

        st.success("""
### 🏗 Structural

- Overall Quality
- Living Area
- Basement Area
- Garage Area
- Bedrooms
- Bathrooms
""")

        st.success("""
### 📍 Location

- Neighborhood
- Sale Condition
- Lot Area
""")

    with col2:

        st.success("""
### 🏠 Construction

- Year Built
- Year Remodeled
- Exterior Quality
- Basement Quality
""")

        st.success("""
### ✨ Amenities

- Garage
- Fireplace
- Swimming Pool
- Central Air
""")

    st.write("")

    # ==========================================
    # Data Pipeline
    # ==========================================

    st.subheader("⚙ Machine Learning Pipeline")

    st.code("""
Raw Dataset
     │
     ▼
Missing Value Handling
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
Prediction
""")

    st.write("")

    # ==========================================
    # Model Performance
    # ==========================================

    st.subheader("🤖 Model Performance")

    m1, m2, m3 = st.columns(3)

    m1.metric("Best Model", "XGBoost")
    m2.metric("R² Score", "93.1%")
    m3.metric("Status", "Excellent")

    st.success("""
The XGBoost Regression model achieved the best overall performance,
providing highly accurate house price predictions while maintaining
excellent generalization on unseen data.
""")

    st.write("")

    # ==========================================
    # Key Features
    # ==========================================

    st.subheader("⭐ Most Important Features")

    st.markdown("""
- Overall Quality
- Living Area
- Neighborhood
- Garage Capacity
- Year Built
- Basement Area
- Exterior Quality
- Kitchen Quality
""")

    st.write("")

    # ==========================================
    # Project Highlights
    # ==========================================

    st.subheader("🚀 Project Highlights")

    left, right = st.columns(2)

    with left:

        st.info("""
✅ Complete ML Pipeline

✅ Data Cleaning

✅ Feature Engineering

✅ Model Evaluation

✅ Hyperparameter Tuning
""")

    with right:

        st.info("""
✅ Streamlit Deployment

✅ Interactive UI

✅ Real-Time Prediction

✅ Production Ready

✅ Scalable Design
""")

    st.write("")

    # ==========================================
    # Prediction Workflow
    # ==========================================

    st.subheader("🔮 Prediction Workflow")

    st.markdown("""
1. User enters property information.

2. Data is preprocessed.

3. Features are engineered.

4. Trained XGBoost model predicts price.

5. Final estimated house price is displayed.
""")

    st.write("")

    # ==========================================
    # Conclusion
    # ==========================================

    st.subheader("📌 Conclusion")

    st.success("""
HomeWorth AI demonstrates a complete end-to-end Machine Learning
Regression project—from data preprocessing and feature engineering
to model optimization and real-time deployment using Streamlit.

The application delivers accurate, fast, and user-friendly house
price predictions suitable for educational, portfolio, and
demonstration purposes.
""")