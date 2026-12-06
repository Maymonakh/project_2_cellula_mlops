import os
"""Final evaluation: compare the three trained models on the same test set,
save reports/metrics.json + reports/model_comparison.png and log them to MLflow."""
import json

import joblib
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import mlflow
import numpy as np
import pandas as pd
import yaml
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

with open("config/params.yaml", "r") as file:
    params = yaml.safe_load(file)

test_data = pd.read_csv("data/processed/test_scaled.csv")
X_test = test_data.drop(columns=["price"])
y_test = test_data["price"]

models = {
    "linear_regression": "models/linear_regression.pkl",
    "decision_tree": "models/decision_tree.pkl",
    "random_forest": "models/random_forest.pkl",
}

results = {}
for name, path in models.items():
    y_pred = joblib.load(path).predict(X_test)
    mse = mean_squared_error(y_test, y_pred)
    results[name] = {
        "MAE": float(mean_absolute_error(y_test, y_pred)),
        "MSE": float(mse),
        "RMSE": float(np.sqrt(mse)),
        "R2": float(r2_score(y_test, y_pred)),
    }

best_model = min(results, key=lambda m: results[m]["RMSE"])
report = {"best_model": best_model, **results}

os.makedirs("reports", exist_ok=True)
with open("reports/metrics.json", "w") as file:
    json.dump(report, file, indent=2)

# bar chart: RMSE per model
plt.figure(figsize=(8, 5))
plt.bar(list(results), [results[m]["RMSE"] for m in results])
plt.title(f"Model comparison (RMSE) - best: {best_model}")
plt.ylabel("RMSE")
plt.tight_layout()
plt.savefig("reports/model_comparison.png")
plt.close()

mlflow.set_tracking_uri(params["mlflow"]["tracking_uri"])
mlflow.set_experiment(params["mlflow"]["experiment_name"])
with mlflow.start_run(run_name="final_evaluation"):
    mlflow.set_tag("stage", "evaluate")
    mlflow.log_param("best_model", best_model)
    for name, metrics in results.items():
        for metric, value in metrics.items():
            mlflow.log_metric(f"{name}_{metric}", value)
    mlflow.log_artifact("reports/metrics.json")
    mlflow.log_artifact("reports/model_comparison.png")

print("Evaluation results:")
for name, metrics in results.items():
    print(name, {k: round(v, 3) for k, v in metrics.items()})
print("Best model:", best_model)
