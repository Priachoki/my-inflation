# My Inflation

A web app that calculates your personal inflation rate and compares it with Ireland's national rate, using live data from the Central Statistics Office (CSO).

Live app: https://my-inflation-priyanka.streamlit.app/

## How it works

1. The app downloads the latest Consumer Price Index from the CSO open data API.
2. You enter roughly what you spend each month in each category.
3. Your inflation rate is calculated as a weighted average: each category's price change counts in proportion to how much you spend on it.
4. The app shows your rate next to the national rate, and a chart of which categories affect it most.

## Built with

Python, pandas, Streamlit, Altair, CSO PxStat API

## Data source change

During the project, the CSO replaced the table I was using (CPM01) with a new one (CPM20) that uses updated spending categories. I updated the app to use the new table and made it less sensitive to changes in label wording.

## Run locally

```
git clone https://github.com/Priachoki/my-inflation.git
cd my-inflation
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

## Author

Priyanka Achoki - [LinkedIn](https://www.linkedin.com/in/priyanka-achoki/) - [GitHub](https://github.com/Priachoki)

Data: Central Statistics Office, Ireland (CC BY 4.0)