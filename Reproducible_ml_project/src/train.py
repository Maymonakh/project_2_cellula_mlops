
import os

import pandas as pd
import yaml
import mlflow
import mlflow.sklearn
import joblib

from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
from sklearn.metrics import mean_squared_error
from sklearn.metrics import r2_score

import numpy as np


with open("config/params.yaml", "r") as file:
    params = yaml.safe_load(file)


with open("data/raw/data.csv.dvc", "r") as file:
    raw_data_md5 = yaml.safe_load(file)["outs"][0]["md5"]


train_data = pd.read_csv("data/processed/train_scaled.csv")
test_data = pd.read_csv("data/processed/test_scaled.csv")


X_train = train_data.drop(columns=["price"])
y_train = train_data["price"]

X_test = test_data.drop(columns=["price"])
y_test = test_data["price"]


model = LinearRegression(
    fit_intercept=params["model"]["fit_intercept"]
)


mlflow.set_tracking_uri(params["mlflow"]["tracking_uri"])
mlflow.set_experiment(
    params["mlflow"]["experiment_name"]
)


with mlflow.start_run(run_name="linear_regression"):

    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)

    mae = mean_absolute_error(y_test, y_pred)
    mse = mean_squared_error(y_test, y_pred)
    rmse = np.sqrt(mse)
    r2 = r2_score(y_test, y_pred)

    mlflow.log_param(
        "model_name",
        params["model"]["name"]
    )

    mlflow.log_param(
        "fit_intercept",
        params["model"]["fit_intercept"]
    )

    mlflow.log_param(
        "random_state",
        params["training"]["random_state"]
    )

    mlflow.log_param("test_size", params["data"]["test_size"])
    mlflow.log_param("max_price", params["preprocess"]["max_price"])

    mlflow.log_metric("MAE", mae)
    mlflow.log_metric("MSE", mse)
    mlflow.log_metric("RMSE", rmse)
    mlflow.log_metric("R2", r2)

    mlflow.sklearn.log_model(
        model,
        name="linear_regression_model"
    )

    mlflow.log_artifact("config/params.yaml")
    mlflow.set_tag("raw_data_dvc_md5", raw_data_md5)

    os.makedirs("models", exist_ok=True)
    joblib.dump(model, "models/linear_regression.pkl")

    print("\nModel Evaluation Results:")
    print("-------------------------")
    print("MAE:", mae)
    print("MSE:", mse)
    print("RMSE:", rmse)
    print("R2 Score:", r2)


print("\nModel Training Completed Successfully!")
print("Model saved successfully!")
print("Experiment logged in MLflow!")
