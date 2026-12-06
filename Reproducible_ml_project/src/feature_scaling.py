
import os
import pandas as pd
import joblib

from sklearn.preprocessing import StandardScaler


train_data = pd.read_csv("data/processed/train.csv")
test_data = pd.read_csv("data/processed/test.csv")


# Separate features and target
X_train = train_data.drop(columns=["price"])
y_train = train_data["price"]

X_test = test_data.drop(columns=["price"])
y_test = test_data["price"]


scaler = StandardScaler()

X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)


X_train_scaled = pd.DataFrame(
    X_train_scaled,
    columns=X_train.columns,
    index=X_train.index
)

X_test_scaled = pd.DataFrame(
    X_test_scaled,
    columns=X_test.columns,
    index=X_test.index
)


train_scaled = X_train_scaled.copy()
train_scaled["price"] = y_train

test_scaled = X_test_scaled.copy()
test_scaled["price"] = y_test


print("Scaled Training Dataset Shape:")
print(train_scaled.shape)

print("\nScaled Testing Dataset Shape:")
print(test_scaled.shape)


# Display mean and standard deviation
print("\nTraining Data Mean (First 5 Features):")
print(X_train_scaled.iloc[:, :5].mean())

print("\nTraining Data Standard Deviation (First 5 Features):")
print(X_train_scaled.iloc[:, :5].std())


# Save the fitted scaler
os.makedirs("models", exist_ok=True)
joblib.dump(scaler, "models/scaler.pkl")

print("\nScaler saved successfully!")


os.makedirs("data/processed", exist_ok=True)
train_scaled.to_csv("data/processed/train_scaled.csv", index=False)
test_scaled.to_csv("data/processed/test_scaled.csv", index=False)


print("\nFeature Scaling Completed Successfully!")
print("Scaled datasets saved successfully!")
