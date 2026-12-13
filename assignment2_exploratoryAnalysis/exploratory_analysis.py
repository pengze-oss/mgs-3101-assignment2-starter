from pathlib import Path
import pandas as pd

# Load the original starter dataset without modifying it.
data_path = Path(__file__).resolve().parents[1] / "data" / "Sales-Export_2019-2020.csv"
df = pd.read_csv(data_path, thousands=",")
df.columns = df.columns.str.strip()
for column in ["order_value_EUR", "cost"]:
    df[column] = pd.to_numeric(df[column].astype(str).str.replace(",", "", regex=False), errors="coerce")
df["date"] = pd.to_datetime(df["date"], format="%m/%d/%Y", errors="coerce")

print("\nDataset shape:", df.shape)

print("\nColumn data types:\n", df.dtypes)

print("\nFirst five rows:\n", df.head().to_string(index=False))

print("\nMissing values by column:\n", df.isna().sum())
print("Duplicate order IDs:", df["order_id"].duplicated().sum())

numeric = ["order_value_EUR", "cost"]
print("\nDescriptive statistics:\n", df[numeric].agg(["count", "mean", "median", "min", "max", "std"]).round(2))

category_sales = df.groupby("category")["order_value_EUR"].agg(["count", "sum", "mean"]).sort_values("sum", ascending=False)
print("\nCategory sales:\n", category_sales.round(2))

highest = df["order_value_EUR"].max()
lowest = df["order_value_EUR"].min()
print("\nHighest order value:", highest)
print(df.loc[df["order_value_EUR"].eq(highest)].to_string(index=False))
print("\nLowest order value:", lowest)
print(df.loc[df["order_value_EUR"].eq(lowest)].to_string(index=False))

average = df["order_value_EUR"].mean()
threshold = 100000  # Illustrative planning benchmark, not a company target.
if average >= threshold:
    print(f"Average order value EUR {average:,.2f} meets the EUR {threshold:,} benchmark.")
else:
    print(f"Average order value EUR {average:,.2f} is below the EUR {threshold:,} benchmark.")

print("\nFindings summary")
print(f"The dataset contains {len(df)} orders and {len(df.columns)} columns.")
print(f"Total revenue: EUR {df['order_value_EUR'].sum():,.2f}.")
print(f"Mean order value: EUR {average:,.2f}; median: EUR {df['order_value_EUR'].median():,.2f}.")
print(f"Top revenue category: {category_sales.index[0]}.")

print("\nRecommendation 1: prioritize high-revenue categories")
print(category_sales.head(3).round(2))
print("\nRecommendation 2: test promotion of high-value categories")
print(category_sales.sort_values("mean", ascending=False).head(3).round(2))
print("\nRecommendation 3: monitor gross margins by category")
margin = df.groupby("category")[numeric].sum()
margin["gross_profit"] = margin["order_value_EUR"] - margin["cost"]
margin["gross_margin_pct"] = 100 * margin["gross_profit"] / margin["order_value_EUR"]
print(margin.sort_values("gross_margin_pct", ascending=False).round(2))
