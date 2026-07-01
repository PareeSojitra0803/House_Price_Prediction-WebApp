import pandas as pd
import numpy as np


def prepare_input(user_input):

    # -----------------------------
    # Default Values
    # -----------------------------

    data = {

        # Numerical
        "Id":1,
        "MSSubClass":20,
        "LotFrontage":70,
        "LotArea":9000,
        "Neighborhood":8,
        "OverallQual":6,
        "OverallCond":5,
        "YearBuilt":2000,
        "YearRemodAdd":2005,
        "MasVnrArea":0,
        "ExterQual":3,
        "BsmtQual":3,
        "BsmtFinSF1":500,
        "BsmtFinSF2":0,
        "BsmtUnfSF":400,
        "TotalBsmtSF":900,
        "1stFlrSF":900,
        "2ndFlrSF":700,
        "LowQualFinSF":0,
        "GrLivArea":1600,
        "BsmtFullBath":1,
        "BsmtHalfBath":0,
        "FullBath":2,
        "HalfBath":1,
        "BedroomAbvGr":3,
        "KitchenAbvGr":1,
        "KitchenQual":3,
        "TotRmsAbvGrd":7,
        "Fireplaces":1,
        "FireplaceQu":3,
        "GarageYrBlt":2000,
        "GarageCars":2,
        "GarageArea":500,
        "WoodDeckSF":0,
        "OpenPorchSF":40,
        "EnclosedPorch":0,
        "3SsnPorch":0,
        "ScreenPorch":0,
        "PoolArea":0,
        "MiscVal":0,
        "MoSold":6,
        "YrSold":2010,

        # Engineered
        "TotalSF":2500,
        "HouseAge":10,
        "RemodAge":5,
        "HasGarage":1,
        "HasPool":0,

        # Categoricals
        "MSZoning":"RL",
        "Street":"Pave",
        "Alley":"None",
        "LotShape":"Reg",
        "LandContour":"Lvl",
        "Utilities":"AllPub",
        "LotConfig":"Inside",
        "LandSlope":"Gtl",
        "Condition1":"Norm",
        "Condition2":"Norm",
        "BldgType":"1Fam",
        "HouseStyle":"1Story",
        "RoofStyle":"Gable",
        "RoofMatl":"CompShg",
        "MasVnrType":"None",
        "ExterCond":"TA",
        "Foundation":"PConc",
        "BsmtCond":"TA",
        "BsmtExposure":"No",
        "BsmtFinType1":"GLQ",
        "BsmtFinType2":"Unf",
        "Heating":"GasA",
        "HeatingQC":"Ex",
        "CentralAir":"Y",
        "Electrical":"SBrkr",
        "Functional":"Typ",
        "GarageType":"Attchd",
        "GarageFinish":"RFn",
        "GarageQual":"TA",
        "GarageCond":"TA",
        "PavedDrive":"Y",
        "PoolQC":"None",
        "Fence":"None",
        "MiscFeature":"None",
        "SaleType":"WD",
        "SaleCondition":"Normal"

    }

    # -----------------------------
    # Replace with User Inputs
    # -----------------------------

    data.update(user_input)

    # -----------------------------
    # Engineered Features
    # -----------------------------

    data["TotalSF"] = (
        data["TotalBsmtSF"] +
        data["1stFlrSF"] +
        data["2ndFlrSF"]
    )

    data["HouseAge"] = data["YrSold"] - data["YearBuilt"]

    data["RemodAge"] = data["YrSold"] - data["YearRemodAdd"]

    data["HasGarage"] = 1 if data["GarageArea"] > 0 else 0

    data["HasPool"] = 1 if data["PoolArea"] > 0 else 0

    return pd.DataFrame([data])


def predict_price(model, user_input):

    X = prepare_input(user_input)

    prediction = model.predict(X)[0]

    return np.expm1(prediction)