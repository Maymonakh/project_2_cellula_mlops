
import pandas as pd
import joblib

test_data = pd.read_csv("data/processed/test_scaled.csv")

# Separate features and actual prices
X_test = test_data.drop(columns=["price"])
y_test = test_data["price"]

model = joblib.load("models/linear_regression.pkl")

# Select the first 10 houses
sample = X_test.iloc[:10]
actual_prices = y_test.iloc[:10]

predicted_prices = model.predict(sample)

# Compare actual and predicted prices
results = pd.DataFrame({
    "Actual Price": actual_prices.values,
    "Predicted Price": predicted_prices
})

# Calculate absolute error
results["Absolute Error"] = abs(
    results["Actual Price"] - results["Predicted Price"]
)

print("House Price Predictions")
print("-----------------------")
print(results.to_string(index=False))

