
import joblib
import pandas as pd


def test_model_loads():
    model = joblib.load("models/linear_regression.pkl")

    assert model is not None


def test_scaler_loads():
    scaler = joblib.load("models/scaler.pkl")

    assert scaler is not None


def test_model_prediction():
    preprocessor = joblib.load("models/preprocessor.pkl")
    scaler = joblib.load("models/scaler.pkl")
    model = joblib.load("models/linear_regression.pkl")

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

    encoded_data = preprocessor.transform(sample)

    feature_names = preprocessor.get_feature_names_out()

    encoded_data = pd.DataFrame(
        encoded_data,
        columns=feature_names
    )

    scaled_data = scaler.transform(encoded_data)

    scaled_data = pd.DataFrame(
        scaled_data,
        columns=feature_names
    )

    prediction = model.predict(scaled_data)

    assert len(prediction) == 1
    assert isinstance(float(prediction[0]), float)
    assert prediction[0] > 0
