# ==========================================
# HomeWorth AI
# House Price Prediction Web App
# ==========================================

import streamlit as st

from views.home import home_page
from views.prediction import prediction_page
from views.insights import insights_page
from views.about import about_page

from utils.styles import load_css


# ==========================================
# Page Configuration
# ==========================================

st.set_page_config(
    page_title="HomeWorth AI",
    page_icon="🏡",
    layout="wide",
    initial_sidebar_state="collapsed"
)

load_css()


# ==========================================
# Session State
# ==========================================

if "page" not in st.session_state:
    st.session_state.page = "Home"


# ==========================================
# Top Header
# ==========================================

left, right = st.columns([4, 5])

with left:

    logo_col, text_col = st.columns([1, 4])

    with logo_col:
        st.image("assets/logo.png", width=65)

    with text_col:
        st.markdown(
            """
### 🏡 HomeWorth AI
*Smart House Price Prediction*
"""
        )

with right:

    nav1, nav2, nav3, nav4 = st.columns(4)

    with nav1:
        if st.button("🏠 Home", use_container_width=True):
            st.session_state.page = "Home"

    with nav2:
        if st.button("🔮 Prediction", use_container_width=True):
            st.session_state.page = "Prediction"

    with nav3:
        if st.button("📊 Insights", use_container_width=True):
            st.session_state.page = "Insights"

    with nav4:
        if st.button("ℹ️ About", use_container_width=True):
            st.session_state.page = "About"

st.divider()


# ==========================================
# Routing
# ==========================================

if st.session_state.page == "Home":
    home_page()

elif st.session_state.page == "Prediction":
    prediction_page()

elif st.session_state.page == "Insights":
    insights_page()

elif st.session_state.page == "About":
    about_page()