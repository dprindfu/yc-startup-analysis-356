"""Streamlit dashboard: which YC startup industries succeed?

Run from the project's top folder:  streamlit run dashboard.py
(run python pipeline.py first so the data exists)
"""
import pandas as pd
import plotly.express as px
import streamlit as st

from src.config import CLEAN_PATH, DEFAULT_START_YEAR, DEFAULT_END_YEAR, MIN_GROUP_SIZE
from src.transform import filter_years, outcome_rates, industry_year_matrix


@st.cache_data
def load_data(path):
    """Read the cleaned company CSV once; Streamlit reuses it on every rerun."""
    return pd.read_csv(path)


st.title("Which YC startup industries succeed?")
st.caption("Y Combinator companies by outcome. Exit = acquired or public. Failed = inactive.")

try:
    companies = load_data(CLEAN_PATH)
except FileNotFoundError:
    st.error("No data found. Run `python pipeline.py` first.")
    st.stop()

#Sidebar filter
min_year, max_year = int(companies["batch_year"].min()), int(companies["batch_year"].max())
start, end = st.sidebar.slider("Batch years", min_year, max_year,
                               (DEFAULT_START_YEAR, DEFAULT_END_YEAR))
st.sidebar.info("Companies from recent batches (cohorts) haven't had time to exit or fail, "
                "so their rates look artificially low.")

selected = filter_years(companies, start, end)
rates = outcome_rates(selected)

#KPI row
col1, col2, col3 = st.columns(3)
col1.metric("Companies", len(selected))
col2.metric("Exit rate", f"{(selected['outcome'] == 'Exit').mean():.1%}")
col3.metric("Failure rate", f"{(selected['outcome'] == 'Failed').mean():.1%}")

# Exit Versus Survival by Industry - Chart 1
long = rates.melt(id_vars="industry", value_vars=["Exit", "survival_rate"],
                  var_name="metric", value_name="rate")
long["metric"] = long["metric"].replace({"survival_rate": "Survival rate", "Exit": "Exit rate"})
fig1 = px.bar(long, x="industry", y="rate", color="metric", barmode="group",
              title="Exit rate vs. survival rate by industry")
fig1.update_yaxes(tickformat=".0%")
st.plotly_chart(fig1, use_container_width=True)
st.caption(f"Industries with fewer than {MIN_GROUP_SIZE} companies are hidden.")

# Heatmap of Exit Rate by Industry - Chart 2
matrix = industry_year_matrix(selected)
fig2 = px.imshow(matrix, color_continuous_scale="Blues", aspect="auto",
                 title="Exit rate by industry and batch year")
st.plotly_chart(fig2, use_container_width=True)

# Recency Issue - Chart 3
by_year = pd.crosstab(companies["batch_year"], companies["outcome"], normalize="index").reset_index()
fig3 = px.line(by_year, x="batch_year", y=["Exit", "Failed"],
               title="Exit and failure rate by batch year (all companies)")
fig3.add_vrect(x0=start, x1=end, fillcolor="gray", opacity=0.15, line_width=0)
st.plotly_chart(fig3, use_container_width=True)
st.caption("Shaded area = the years selected in the sidebar. Rates fall for recent "
           "batches because those companies haven't had time to exit or fail yet.")

# Table
st.subheader("Outcome rates")
st.dataframe(rates)