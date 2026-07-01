# ==========================================
# Load Trained Model
# ==========================================

import streamlit as st
import joblib


@st.cache_resource
def load_model():

    model = joblib.load("models/house_price_model.pkl")

    return model