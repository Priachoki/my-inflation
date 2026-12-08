"""Download and clean Irish CPI data from the CSO API."""
import pandas as pd

# CSO table CPM20 (replaced CPM01 in Feb 2026)
URL = ("https://ws.cso.ie/public/api.restful/"
       "PxStat.Data.Cube_API.ReadDataset/CPM20/CSV/1.0/en")


def load_yearly_changes():
    """Return a table: one row per month, one column per category,
    values = % price change over 12 months."""
    df = pd.read_csv(URL)
    yearly = df[df["Statistic Label"].str.contains("12 month", case=False)]
    yearly = yearly.dropna(subset=["VALUE"])
    table = yearly.pivot(index="TLIST(M1)", columns="Commodity Group", values="VALUE")
    return table.sort_index()


def latest_rates(table):
    """Return (month, national rate, rates per category) for the latest month."""
    month = table.index.max()
    row = table.loc[month]
    return month, row["All Items"], row.drop("All Items")