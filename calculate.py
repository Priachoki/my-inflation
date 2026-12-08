"""Calculate a person's own inflation rate."""


def personal_inflation(spending, category_rates):
    """spending = {category: euros per month}; category_rates = % change per category.
    Returns the personal inflation rate and each category's contribution."""
    total = sum(spending.values())
    contributions = {}
    for category, euros in spending.items():
        share = euros / total
        contributions[category] = share * category_rates[category]
    return sum(contributions.values()), contributions


if __name__ == "__main__":
    from pipeline import load_yearly_changes, latest_rates

    month, national_rate, category_rates = latest_rates(load_yearly_changes())
    example = {
        "Housing, water, electricity, gas and other fuels": 900,
        "Food and non-alcoholic beverages": 300,
        "Transport": 150,
    }
    rate, _ = personal_inflation(example, category_rates)
    print(f"Month {month}: national {national_rate:.1f}%, example person {rate:.1f}%")