
import joblib
import pandas as pd


def test_preprocessor_loads():
    preprocessor = joblib.load("models/preprocessor.pkl")

    assert preprocessor is not None


def test_preprocessor_output_shape():
    preprocessor = joblib.load("models/preprocessor.pkl")

    sample = pd.DataFrame([{
        "bedrooms": 3,
        "bathrooms": 2,
        "sqft_living": 1800,
        "sqft_lot": 5000,
        "floors": 1,
        "waterfront": 0,
        "view": 0,
        "condition": 3,
        "sqft_above": 1500,
        "sqft_basement": 300,
        "yr_built": 1990,
        "yr_renovated": 0,
        "city": "Seattle",
        "statezip": "WA 98103",
        "sale_month": 6,
        "is_renovated": 0
    }])

    transformed_data = preprocessor.transform(sample)

    assert transformed_data.shape == (1, 134)


def test_preprocessor_handles_unknown_city():
    preprocessor = joblib.load("models/preprocessor.pkl")

    sample = pd.DataFrame([{
        "bedrooms": 3,
        "bathrooms": 2,
        "sqft_living": 1800,
        "sqft_lot": 5000,
        "floors": 1,
        "waterfront": 0,
        "view": 0,
        "condition": 3,
        "sqft_above": 1500,
        "sqft_basement": 300,
        "yr_built": 1990,
        "yr_renovated": 0,
        "city": "Unknown City",
        "statezip": "WA 98103",
        "sale_month": 6,
        "is_renovated": 0
    }])

    transformed_data = preprocessor.transform(sample)

    assert transformed_data.shape == (1, 134)
