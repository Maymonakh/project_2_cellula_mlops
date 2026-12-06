import pandas as pd
import matplotlib.pyplot as plt


df = pd.read_csv("data/raw/data.csv")

print("First 5 Rows:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nDataset Information:")
df.info()

print("\nMissing Values:")
print(df.isnull().sum())

print("\nStatistical Summary:")
print(df.describe())

print("\nZero Values Analysis:")

columns_to_check = [
    "price",
    "bedrooms",
    "bathrooms",
    "yr_renovated"
]

for column in columns_to_check:
    zero_count = (df[column] == 0).sum()
    print(f"{column}: {zero_count} zero values")


print("\nHouses with Zero Prices:")
print(
    df[df["price"] == 0][
        ["price", "bedrooms", "bathrooms", "sqft_living", "city"]
    ].head(10)
)

print("\nHouses with Zero Bedrooms:")
print(df[df["bedrooms"] == 0])

print("\nHouses with Zero Bathrooms:")
print(df[df["bathrooms"] == 0])

print("\nDuplicate Rows:")
print(df.duplicated().sum())

print("\nPrice Distribution:")
print(df["price"].describe())

print("\nTop 10 Highest House Prices:")
print(
    df.nlargest(10, "price")[
        ["price", "bedrooms", "bathrooms", "sqft_living", "city"]
    ]
)


# Check unusually high house prices
print("\nHouses Above $1 Million:")
print((df["price"] > 1_000_000).sum())

print("\nHouses Above $5 Million:")
print((df["price"] > 5_000_000).sum())

print("\nDetails of Houses Above $5 Million:")
print(
    df[df["price"] > 5_000_000][
        ["price", "bedrooms", "bathrooms", "sqft_living", "city"]
    ]
)

df["price_per_sqft"] = df["price"] / df["sqft_living"]


# Display price per square foot for expensive houses
print("\nPrice Per Square Foot for Houses Above $5 Million:")
print(
    df[df["price"] > 5_000_000][
        ["price", "sqft_living", "price_per_sqft", "city"]
    ]
)


# Select houses with valid prices for analysis
valid_prices = df[df["price"] > 0]


# Plot house price distribution
plt.figure(figsize=(10, 5))

plt.hist(valid_prices["price"], bins=50)

plt.title("House Price Distribution")
plt.xlabel("Price")
plt.ylabel("Number of Houses")

plt.tight_layout()
plt.savefig("reports/price_distribution.png")
plt.close()


# Plot house price boxplot
plt.figure(figsize=(10, 5))

plt.boxplot(valid_prices["price"])

plt.title("House Price Boxplot")
plt.ylabel("Price")

plt.tight_layout()
plt.savefig("reports/price_boxplot.png")
plt.close()


# Plot relationship between living area and house price
plt.figure(figsize=(10, 5))

plt.scatter(
    valid_prices["sqft_living"],
    valid_prices["price"],
    alpha=0.5
)

plt.title("House Price vs Living Area")
plt.xlabel("Living Area (sqft)")
plt.ylabel("Price")

plt.tight_layout()
plt.savefig("reports/price_vs_living_area.png")
plt.close()


# Calculate correlation between price and living area
correlation = valid_prices[
    ["price", "sqft_living"]
].corr()

print("\nPrice and Living Area Correlation:")
print(correlation)


print("\nExploration Completed Successfully!")
