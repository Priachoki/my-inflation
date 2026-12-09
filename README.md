# My Inflation

A web app that calculates your personal inflation rate and compares it with Ireland's national rate, using live data from the Central Statistics Office (CSO). It includes an AI assistant that explains your result and answers "what if" questions about your spending.

Live app: https://my-inflation-priyanka.streamlit.app/
(Hosted on a free tier. If the app is asleep, click the button to wake it. This takes about 30 seconds.)

![Personal inflation result and chart](images/app-result.png)

![AI assistant answering a what-if question](images/app-chat.png)

## How it works

1. The app downloads the latest Consumer Price Index from the CSO open data API and caches it for 24 hours.
2. You enter roughly what you spend each month in each category.
3. Your inflation rate is calculated as a weighted average: each category's price change counts in proportion to how much you spend on it.
4. The app shows your rate next to the national rate, and a chart of which categories affect it most.

## AI assistant

- Gives budgeting tips based on your own numbers, starting with the category that affects your inflation most.
- Answers "what if" questions, such as "What if I cut my rent to 700 euro?". The AI calls a Python function to recalculate your inflation, so the numbers come from the app's own calculation, not from the AI.
- Follows rules set in the system prompt: only quote figures from the app, no investment or loan advice, Irish context, and only questions about spending, saving and inflation.
- Only your spending figures are sent to the AI.

## Built with

Python, pandas, Streamlit, Altair, Groq API (openai/gpt-oss-20b), CSO PxStat API, Streamlit Community Cloud

## Project structure

- `pipeline.py` - downloads and cleans the CSO data
- `calculate.py` - personal inflation and what-if calculations
- `advisor.py` - AI assistant: prompt, rules and the what-if tool
- `app.py` - the Streamlit web app

## Problems I solved

- **Data source change:** the CSO replaced the table I was using (CPM01) with a new one (CPM20) that uses updated spending categories. I switched to the new table and made the filtering less sensitive to changes in label wording.
- **Invented numbers:** early versions of the assistant sometimes made up figures. I changed the what-if tool to return every number the AI might need, and added a rule that it may only quote numbers from the app.
- **Answer order:** the assistant listed small categories first. I updated the prompt so it starts with the category that adds the most to your inflation.
- **Wrong country context:** the assistant sometimes mentioned UK services such as the NHS. I added a rule to use Irish services such as the HSE.

## Run locally

```
git clone https://github.com/Priachoki/my-inflation.git
cd my-inflation
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

Get a free API key from console.groq.com and save it in `.streamlit/secrets.toml`:

```
GROQ_API_KEY = "your-key-here"
```

Then run:

```
streamlit run app.py
```

## Author

Priyanka Achoki - [LinkedIn](https://www.linkedin.com/in/priyanka-achoki/) - [GitHub](https://github.com/Priachoki)

Data: Central Statistics Office, Ireland (CC BY 4.0)