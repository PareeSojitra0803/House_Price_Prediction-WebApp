# ==========================================
# Prediction Page
# ==========================================

import streamlit as st

from utils.load_model import load_model
from utils.predictor import predict_price


def prediction_page():

    st.title("🔮 House Price Prediction")

    st.write(
        """
        Enter the property details below to estimate the market value
        using our trained **XGBoost Regression Model**.
        """
    )

    st.divider()

    # ==================================================
    # Property Details
    # ==================================================

    with st.expander("🏠 Property Details", expanded=True):

        c1, c2 = st.columns(2)

        with c1:

            neighborhood_map = {
                "NAmes": 0,
                "CollgCr": 1,
                "OldTown": 2,
                "Edwards": 3,
                "Somerst": 4,
                "Gilbert": 5,
                "NridgHt": 6,
                "Sawyer": 7,
                "NWAmes": 8,
                "BrkSide": 9
            }

            selected_neighborhood = st.selectbox(
                "Neighborhood",
                list(neighborhood_map.keys())
            )

            neighborhood = neighborhood_map[selected_neighborhood]

            bldgtype = st.selectbox(
                "Building Type",
                [
                    "1Fam",
                    "2fmCon",
                    "Duplex",
                    "Twnhs",
                    "TwnhsE"
                ]
            )

        with c2:

            housestyle = st.selectbox(
                "House Style",
                [
                    "1Story",
                    "2Story",
                    "1.5Fin",
                    "SLvl",
                    "SFoyer"
                ]
            )

            salecondition = st.selectbox(
                "Sale Condition",
                [
                    "Normal",
                    "Partial",
                    "Family",
                    "Alloca",
                    "Abnorml"
                ]
            )

    # ==================================================
    # Construction
    # ==================================================

    with st.expander("🏗 Construction Details", expanded=True):

        c1, c2 = st.columns(2)

        with c1:

            overallqual = st.slider(
                "Overall Quality",
                1,10,6
            )

            yearbuilt = st.number_input(
                "Year Built",
                1872,
                2025,
                2000
            )

            yearremod = st.number_input(
                "Year Remodeled",
                1950,
                2025,
                2005
            )
            
        quality_map = {
            "Ex": 4,
            "Gd": 3,
            "TA": 2,
            "Fa": 1,
            "None": 0
        }

        with c2:

            selected_exter = st.selectbox(
                "Exterior Quality",
                list(quality_map.keys())
            )
            exterqual = quality_map[selected_exter]

            selected_kitchen = st.selectbox(
                "Kitchen Quality",
                list(quality_map.keys())
            )
            kitchenqual = quality_map[selected_kitchen]

            selected_bsmt = st.selectbox(
                "Basement Quality",
                list(quality_map.keys())
            )
            bsmtqual = quality_map[selected_bsmt]

    # ==================================================
    # Size
    # ==================================================

    with st.expander("📐 Size & Rooms", expanded=True):

        c1, c2 = st.columns(2)

        with c1:

            lotarea = st.number_input(
                "Lot Area",
                1000,
                100000,
                9000
            )

            grlivarea = st.number_input(
                "Living Area",
                300,
                6000,
                1600
            )

            totalbsmtsf = st.number_input(
                "Basement Area",
                0,
                4000,
                900
            )

            garagearea = st.number_input(
                "Garage Area",
                0,
                1500,
                500
            )

        with c2:

            garagecars = st.slider(
                "Garage Capacity",
                0,
                5,
                2
            )

            bedrooms = st.slider(
                "Bedrooms",
                1,
                8,
                3
            )

            bathrooms = st.slider(
                "Bathrooms",
                0,
                4,
                2
            )

            rooms = st.slider(
                "Total Rooms",
                2,
                15,
                7
            )

            fireplaces = st.slider(
                "Fireplaces",
                0,
                4,
                1
            )

    # ==================================================
    # Additional
    # ==================================================

    with st.expander("✨ Additional Features", expanded=True):

        centralair = st.selectbox(
            "Central Air",
            ["Y","N"]
        )

        haspool = st.checkbox(
            "Swimming Pool"
        )

    st.divider()

    if st.button("🏡 Predict House Price", use_container_width=True):

        model = load_model()

        user_input = {

            "Neighborhood": neighborhood,
            "BldgType": bldgtype,
            "HouseStyle": housestyle,
            "SaleCondition": salecondition,

            "OverallQual": overallqual,
            "YearBuilt": yearbuilt,
            "YearRemodAdd": yearremod,

            "ExterQual": exterqual,
            "KitchenQual": kitchenqual,
            "BsmtQual": bsmtqual,

            "LotArea": lotarea,
            "GrLivArea": grlivarea,
            "TotalBsmtSF": totalbsmtsf,
            "GarageArea": garagearea,
            "GarageCars": garagecars,

            "BedroomAbvGr": bedrooms,
            "FullBath": bathrooms,
            "TotRmsAbvGrd": rooms,
            "Fireplaces": fireplaces,

            "CentralAir": centralair,
            "PoolArea": 1 if haspool else 0

        }

        prediction = predict_price(model, user_input)

        st.success("✅ Estimated House Price")

        st.markdown(
            f"""
            ## 💰 ${prediction:,.0f}
            """
        )