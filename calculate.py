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

def what_if(spending, category_rates, changes):
    """Recalculate inflation if some categories change.
    changes = {category: NEW euros per month}"""
    unknown = [c for c in changes if c not in category_rates.index]
    if unknown:
        return {"error": f"Unknown categories: {unknown}. Use the exact category names."}

    new_spending = dict(spending)
    for category, euros in changes.items():
        new_spending[category] = max(0.0, float(euros))   # no negative spending

    if sum(new_spending.values()) == 0:
        return {"error": "Total spending would be zero."}

    current, _ = personal_inflation(spending, category_rates)
    new, new_contributions = personal_inflation(new_spending, category_rates)
    return {
        "current_rate": round(current, 2),
        "new_rate": round(new, 2),
        "current_monthly_spending": round(sum(spending.values()), 2),
        "new_monthly_spending": round(sum(new_spending.values()), 2),
        "new_contributions": {c: round(p, 2)
                              for c, p in new_contributions.items() if p != 0},
    }