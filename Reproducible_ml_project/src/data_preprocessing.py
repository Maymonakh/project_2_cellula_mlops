import os
import pandas as pd
import yaml

with open("config/params.yaml", "r") as file:
    params = yaml.safe_load(file)

df = pd.read_csv("data/raw/data.csv")

print("Original Dataset Shape:")
print(df.shape)


# Remove houses with zero prices
df = df[df["price"] > 0]


#remove extremely expensive houses (outliers).
max_price = params["preprocess"]["max_price"]
if max_price is not None:
    df = df[df["price"] <= max_price]


# Remove houses with zero bedrooms
df = df[df["bedrooms"] > 0]


# Remove houses with zero bathrooms
df = df[df["bathrooms"] > 0]


print("\nCleaned Dataset Shape:")
print(df.shape)

print("\nZero Values After Cleaning:")
print("Price:", (df["price"] == 0).sum())
print("Bedrooms:", (df["bedrooms"] == 0).sum())
print("Bathrooms:", (df["bathrooms"] == 0).sum())

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

print("\nDuplicate Rows After Cleaning:")
print(df.duplicated().sum())

print("\nData Types:")
print(df.dtypes)


# Convert date column to datetime
df["date"] = pd.to_datetime(df["date"])


# Extract year and month from date
df["sale_year"] = df["date"].dt.year
df["sale_month"] = df["date"].dt.month


# Check unique values in date features
print("\nUnique Sale Years:")
print(df["sale_year"].unique())

print("\nUnique Sale Months:")
print(df["sale_month"].unique())


# Display new date features
print("\nNew Date Features:")
print(df[["date", "sale_year", "sale_month"]].head())


# Remove unnecessary date columns
df = df.drop(columns=["date", "sale_year"])


# Display columns after date processing
print("\nColumns After Removing Date Columns:")
print(df.columns.tolist())

categorical_columns = ["street", "city", "statezip", "country"]

print("\nUnique Values in Categorical Columns:")

for column in categorical_columns:
    print(f"{column}: {df[column].nunique()} unique values")


# Remove unnecessary categorical columns
df = df.drop(columns=["street", "country"])


print("\nColumns After Removing Unnecessary Columns:")
print(df.columns.tolist())

print("\nInvalid Values Analysis:")

print("Zero Living Area:", (df["sqft_living"] == 0).sum())
print("Zero Lot Area:", (df["sqft_lot"] == 0).sum())
print("Zero Floors:", (df["floors"] == 0).sum())
print("Invalid Building Year:", (df["yr_built"] <= 0).sum())


print("\nNumerical Columns Statistical Summary:")
print(df.describe())


# Create a renovation indicator feature
df["is_renovated"] = (df["yr_renovated"] > 0).astype(int)


# Check renovation status
print("\nRenovation Status:")
print(df["is_renovated"].value_counts())


print("\nFinal Dataset Shape:")
print(df.shape)


print("\nFinal Dataset Columns:")
print(df.columns.tolist())


os.makedirs("data/processed", exist_ok=True)
df.to_csv("data/processed/cleaned_data.csv", index=False)

print("\nProcessed dataset saved successfully!")
