# Which Y Combinator Startup Industries Succeed?

## Description
This pipeline analyzes the outcomes of around 6,400 Y Combinator startups to show which industries most often exit (acquired or public) and which most often fail. It would be most useful for a founder or early-stage investor. It downloads the YC company list, classifies each company as Exit, Failed or Active and then computes exit, failure and survival rates by industry. It then shows them using a Streamlit dashboard with an interactive slider for selecting the range of years for the user to look at data from across the visuals. Because recent companies haven't had time to exit or fail and older data is more sparse, the default analysis uses 2010–2018 batches. In that default time period, Consumer startups fail most often (44.6%), while B2B and Fintech have the most reliable exit rates (about 34–35%). Real Estate & Construction and Education technically had higher exit rates than B2B / Fintech through this period but they were backed by far less data points. 

## How to install and run
From the project's top folder:
```
pip install -r requirements.txt
python pipeline.py              
streamlit run dashboard.py
```

## Data source
[yc-oss API](https://yc-oss.github.io/api/companies/all.json): a free, open-source copy of Y Combinator's public company directory, updated daily. No API key is needed.

## AI use statement
I used Claude to help guide how I could organized the workflow / file architecture of this project- specifically with setting up my .gitignore and requirements files. I also used AI for help resolving occasional syntax errors and bugs I encountered in my code as well as ensuring proper readability of code & docstrings. 