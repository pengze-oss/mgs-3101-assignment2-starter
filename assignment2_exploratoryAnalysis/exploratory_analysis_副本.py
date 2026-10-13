
import pandas as pd
from pathlib import Path

# 1. Load the dataset
# This path works when the script is run from the repository root.
DATA_FILE = Path("data/Sales-Export_2019-2020.csv")

df = pd.read_csv(DATA_FILE)

# Clean column names by removing extra spaces
df.columns = df.columns.str.strip()

# Convert monetary columns from text to numeric values
for column in ["order_value_EUR", "cost"]:
    df[column] = (
        df[column]
        .astype(str)
        .str.replace(",", "", regex=False)
        .str.strip()
    )
    df[column] = pd.to_numeric(df[column], errors="coerce")

# 2. Display dataset structure
print("\n=== 1. DATASET STRUCTURE ===")
print("Number of rows and columns:", df.shape)
print("\nColumn data types:")
print(df.dtypes)
print("\nFirst five rows:")
print(df.head())

# 3. Check data quality
print("\n=== 2. DATA QUALITY ===")
print("\nMissing values per column:")
print(df.isnull().sum())

print("\nDuplicate rows:", df.duplicated().sum())

# 4. Descriptive statistics
numeric_columns = ["order_value_EUR", "cost"]

print("\n=== 3. DESCRIPTIVE STATISTICS ===")
for column in numeric_columns:
    print(f"\nStatistics for {column}:")
    print("Count:", df[column].count())
    print("Mean:", df[column].mean())
    print("Median:", df[column].median())
    print("Minimum:", df[column].min())
    print("Maximum:", df[column].max())
    print("Standard deviation:", df[column].std())

# 5. Group by a categorical column
print("\n=== 4. ANALYSIS BY CATEGORY ===")
category_summary = df.groupby("category")["order_value_EUR"].agg(
    ["count", "mean", "median", "sum"]
)
print(category_summary.sort_values("sum", ascending=False))

# 6. Find the highest and lowest order values
print("\n=== 5. HIGHEST AND LOWEST ORDER VALUES ===")

highest_value = df["order_value_EUR"].max()
lowest_value = df["order_value_EUR"].min()

print("\nHighest order value:", highest_value)
print(df.loc[df["order_value_EUR"] == highest_value])

print("\nLowest order value:", lowest_value)
print(df.loc[df["order_value_EUR"] == lowest_value])

# 7. Conditional check using a threshold
# The threshold is a preliminary benchmark, not an industry standard.
threshold = 100000
average_order_value = df["order_value_EUR"].mean()

print("\n=== 6. THRESHOLD CHECK ===")
print("Threshold: €", threshold)
print("Average order value: €", round(average_order_value, 2))

if average_order_value >= threshold:
    print("The average order value meets or exceeds the €100,000 benchmark.")
else:
    print("The average order value is below the €100,000 benchmark.")

# 8. Prepare data that may support recommendations
print("\n=== 7. SUPPORTING DATA FOR RECOMMENDATIONS ===")

print("\nTotal order value by country:")
print(
    df.groupby("country")["order_value_EUR"]
    .agg(["count", "sum", "mean"])
    .sort_values("sum", ascending=False)
)

print("\nTotal order value by device type:")
print(
    df.groupby("device_type")["order_value_EUR"]
    .agg(["count", "sum", "mean"])
    .sort_values("sum", ascending=False)
)

print("\nTotal order value by sales manager:")
print(
    df.groupby("sales_manager")["order_value_EUR"]
    .agg(["count", "sum", "mean"])
    .sort_values("sum", ascending=False)
)

# 9. Short written summary
print("\n=== 8. SHORT SUMMARY ===")
print(f"The dataset contains {df.shape[0]} rows and {df.shape[1]} columns.")
print(f"The average order value is €{average_order_value:,.2f}.")
print(f"The highest order value is €{highest_value:,.2f}.")
print(f"The lowest order value is €{lowest_value:,.2f}.")
print(
    "The category, country, device, and sales manager summaries "
    "can help identify differences in sales performance."
)
