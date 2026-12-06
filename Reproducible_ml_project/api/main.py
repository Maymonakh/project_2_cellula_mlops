
import joblib
import pandas as pd

from fastapi import FastAPI
from api.schemas import HouseFeatures, PredictionResponse


# Load trained preprocessing objects and model
preprocessor = joblib.load("models/preprocessor.pkl")
scaler = joblib.load("models/scaler.pkl")
model = joblib.load("models/linear_regression.pkl")


app = FastAPI(
    title="House Price Prediction API",
    description="API for predicting house prices using a trained machine learning model.",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "House Price Prediction API is running!"
    }


@app.post("/predict", response_model=PredictionResponse)
def predict_price(house: HouseFeatures):

    house_data = pd.DataFrame([house.model_dump()])

    encoded_data = preprocessor.transform(house_data)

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

    # Predict house price
    prediction = model.predict(scaled_data)

    return {
        "predicted_price": round(float(prediction[0]), 2)
    }
