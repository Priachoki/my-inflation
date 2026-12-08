"""The web app: enter your spending, see your personal inflation."""
import pandas as pd
import streamlit as st
import altair as alt

from calculate import personal_inflation, category_rates, national_rate, latest_month

month = str(latest_month)
st.title("My Inflation")
st.caption(f"Based on official CSO price data, {month[:4]}-{month[4:]}")
st.write("Enter roughly what you spend each month (in €). "
         "Leave a category at 0 if you don't spend on it.")

# One number box per category, in two columns
spending = {}
left, right = st.columns(2)
for i, category in enumerate(category_rates.index):
    column = left if i % 2 == 0 else right
    spending[category] = column.number_input(category, min_value=0, value=0, step=10)

if sum(spending.values()) == 0:
    st.info("Enter at least one amount to see your result.")
else:
    rate, contributions = personal_inflation(spending)

    col1, col2 = st.columns(2)
    col1.metric("Your inflation", f"{rate:.1f}%",
                f"{rate - national_rate:+.1f} pts vs national", delta_color="inverse")
    col2.metric("National inflation", f"{national_rate:.1f}%")

    st.subheader("What's driving your inflation")
    drivers = pd.Series(contributions)
    drivers = drivers[drivers != 0].sort_values(ascending=False)
    chart_data = drivers.reset_index()
    chart_data.columns = ["Category", "Points"]

    chart = alt.Chart(chart_data).mark_bar().encode(
        x=alt.X("Points:Q", title="Percentage points added to your inflation"),
        y=alt.Y("Category:N", sort="-x", title=None,
                axis=alt.Axis(labelLimit=400)),          # show full names
        tooltip=["Category", alt.Tooltip("Points:Q", format=".2f")],
    )
    st.altair_chart(chart)