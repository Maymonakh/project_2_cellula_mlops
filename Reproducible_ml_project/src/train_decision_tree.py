import os
import pandas as pd
import yaml
import mlflow
import mlflow.sklearn
import joblib
import numpy as np

from sklearn.tree import DecisionTreeRegressor
from sklearn.metrics import mean_absolute_error
from sklearn.metrics import mean_squared_error
from sklearn.metrics import r2_score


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


model = DecisionTreeRegressor(
    max_depth=params["decision_tree"]["max_depth"],
    min_samples_split=params["decision_tree"]["min_samples_split"],
    random_state=params["training"]["random_state"]
)


mlflow.set_tracking_uri(params["mlflow"]["tracking_uri"])
mlflow.set_experiment(
    params["mlflow"]["experiment_name"]
)


with mlflow.start_run(run_name="decision_tree"):

    model.fit(X_train, y_train)

    y_train_pred = model.predict(X_train)
    y_pred = model.predict(X_test)

    train_r2 = r2_score(y_train, y_train_pred)

    mae = mean_absolute_error(y_test, y_pred)
    mse = mean_squared_error(y_test, y_pred)
    rmse = np.sqrt(mse)
    r2 = r2_score(y_test, y_pred)

    mlflow.log_param("model_name", "DecisionTreeRegressor")
    mlflow.log_param(
        "max_depth",
        params["decision_tree"]["max_depth"]
    )
    mlflow.log_param(
        "min_samples_split",
        params["decision_tree"]["min_samples_split"]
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
    mlflow.log_metric("Training_R2", train_r2)

    mlflow.sklearn.log_model(
        model,
        name="decision_tree_model",
        skops_trusted_types=["sklearn.tree._tree.Tree"]
    )

    mlflow.log_artifact("config/params.yaml")
    # link this run to the exact raw-data version tracked by DVC
    mlflow.set_tag("raw_data_dvc_md5", raw_data_md5)

    os.makedirs("models", exist_ok=True)
    joblib.dump(model, "models/decision_tree.pkl")

    print("\nDecision Tree Evaluation Results:")
    print("---------------------------------")
    print("Training R2 Score:", train_r2)
    print("Testing R2 Score:", r2)
    print("MAE:", mae)
    print("MSE:", mse)
    print("RMSE:", rmse)


print("\nDecision Tree Training Completed Successfully!")
print("Model saved successfully!")
print("Experiment logged in MLflow!")
