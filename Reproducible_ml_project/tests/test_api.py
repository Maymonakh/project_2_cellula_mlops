
from fastapi.testclient import TestClient

from api.main import app


client = TestClient(app)


# Sample valid house data
valid_house = {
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
}


def test_home_endpoint():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "House Price Prediction API is running!"
    }


def test_valid_prediction():
    response = client.post("/predict", json=valid_house)

    assert response.status_code == 200

    result = response.json()

    assert "predicted_price" in result
    assert isinstance(result["predicted_price"], float)
    assert result["predicted_price"] > 0


def test_invalid_bedrooms():
    invalid_house = valid_house.copy()
    invalid_house["bedrooms"] = 0

    response = client.post("/predict", json=invalid_house)

    assert response.status_code == 422


def test_missing_required_field():
    invalid_house = valid_house.copy()
    del invalid_house["bedrooms"]

    response = client.post("/predict", json=invalid_house)

    assert response.status_code == 422


def test_extra_field():
    invalid_house = valid_house.copy()
    invalid_house["price"] = 500000

    response = client.post("/predict", json=invalid_house)

    assert response.status_code == 422
