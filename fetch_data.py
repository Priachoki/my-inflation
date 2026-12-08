"""Step 1: download Irish price data from the CSO and explore it."""
import os
import pandas as pd

# CSO table CPM01 = Consumer Price Index by spending category, every month
URL = ("https://ws.cso.ie/public/api.restful/"
       "PxStat.Data.Cube_API.ReadDataset/CPM01/CSV/1.0/en")

# Download the data straight into a table (a pandas "DataFrame")
df = pd.read_csv(URL)

# Save a local copy so we don't need to download it every time
os.makedirs("data", exist_ok=True)
df.to_csv("data/cpi_raw.csv", index=False)

# Explore what we got
print("Rows, columns:", df.shape)
print("\nColumn names:", list(df.columns))
print("\nFirst 5 rows:")
print(df.head())

print("\nWhat is measured:")
print(df["Statistic Label"].unique())

category_col = [c for c in df.columns if "Commodity" in c][0]
print("\nSpending categories:")
print(df[category_col].unique())

print("\nMonths covered:", df["Month"].iloc[0], "to", df["Month"].iloc[-1])