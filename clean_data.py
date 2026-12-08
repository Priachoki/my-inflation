"""Step 2: keep only the yearly % change for each category, in a tidy table."""
import pandas as pd

df = pd.read_csv("data/cpi_raw.csv")

# Check the real latest month (rows may not be in date order)
print("Latest month in the data:", df["TLIST(M1)"].max())

# Show the measures in this table, so we can see the exact wording
print("\nMeasures available:")
print(df["Statistic Label"].unique())

# Keep only the 12-month percentage change (match part of the label)
yearly = df[df["Statistic Label"].str.contains("12 month", case=False)]
print("\nUsing:", yearly["Statistic Label"].unique())

# Remove rows with no value (NaN)
yearly = yearly.dropna(subset=["VALUE"])

# Reshape: one row per month, one column per category
table = yearly.pivot(index="TLIST(M1)", columns="Commodity Group", values="VALUE")
table = table.sort_index()
table.to_csv("data/cpi_yearly_change.csv")

# Show the most recent month, highest inflation first
latest = table.index.max()
print(f"\nPrice change over 12 months, month {latest}:")
print(table.loc[latest].sort_values(ascending=False).round(1))