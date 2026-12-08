"""Step 3: calculate a person's own inflation rate."""
import pandas as pd

table = pd.read_csv("data/cpi_yearly_change.csv", index_col=0)
latest_month = table.index.max()
latest = table.loc[latest_month]

national_rate = latest["All Items"]
category_rates = latest.drop("All Items")


def personal_inflation(spending):
    """spending = {category: euros spent per month}.
    Returns the personal inflation rate and each category's contribution."""
    total = sum(spending.values())
    contributions = {}
    for category, euros in spending.items():
        share = euros / total                      # e.g. 900 / 1640 = 55%
        contributions[category] = share * category_rates[category]
    return sum(contributions.values()), contributions


if __name__ == "__main__":
    # Example: only runs when you type "python calculate.py"
    example = {
        "Housing, water, electricity, gas and other fuels": 900,
        "Food and non-alcoholic beverages": 300,
        "Transport": 150,
        "Restaurants and accommodation services": 100,
        "Recreation, sport and culture": 80,
        "Clothing and footwear": 60,
        "Information and communication": 50,
    }

    rate, contributions = personal_inflation(example)

    print(f"Month: {latest_month}")
    print(f"National inflation: {national_rate:.1f}%")
    print(f"Your inflation:     {rate:.1f}%")
    print("\nWhat's driving it (percentage points):")
    for category, points in sorted(contributions.items(), key=lambda x: -x[1]):
        print(f"  {category:55s} {points:5.2f}")