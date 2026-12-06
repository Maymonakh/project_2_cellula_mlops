
import os
import pandas as pd
import yaml
import joblib

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer


with open("config/params.yaml", "r") as file:
    params = yaml.safe_load(file)

df = pd.read_csv("data/processed/cleaned_data.csv")

print("Dataset Shape:")
print(df.shape)


# Separate features and target
X = df.drop(columns=["price"])
y = df["price"]


# Define categorical columns
categorical_columns = ["city", "statezip"]


# Split the dataset into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=params["data"]["test_size"],
    random_state=params["training"]["random_state"]
)


encoder = OneHotEncoder(
    handle_unknown="ignore",
    sparse_output=False
)


preprocessor = ColumnTransformer(
    transformers=[
        ("categorical", encoder, categorical_columns)
    ],
    remainder="passthrough"
)


X_train_encoded = preprocessor.fit_transform(X_train)
X_test_encoded = preprocessor.transform(X_test)

feature_names = preprocessor.get_feature_names_out()


X_train_encoded = pd.DataFrame(
    X_train_encoded,
    columns=feature_names,
    index=X_train.index
)

X_test_encoded = pd.DataFrame(
    X_test_encoded,
    columns=feature_names,
    index=X_test.index
)


# Add target column to training and testing datasets
train_data = X_train_encoded.copy()
train_data["price"] = y_train

test_data = X_test_encoded.copy()
test_data["price"] = y_test


print("\nTraining Dataset Shape:")
print(train_data.shape)

print("\nTesting Dataset Shape:")
print(test_data.shape)


# Save the fitted preprocessor
os.makedirs("models", exist_ok=True)
joblib.dump(preprocessor, "models/preprocessor.pkl")

print("\nPreprocessor saved successfully!")


os.makedirs("data/processed", exist_ok=True)
train_data.to_csv("data/processed/train.csv", index=False)
test_data.to_csv("data/processed/test.csv", index=False)

print("\nFeature Engineering Completed Successfully!")
print("Training and testing datasets saved successfully!")

