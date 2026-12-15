"""Clean the raw YC data and compute outcome rates."""
import pandas as pd

from src.config import OUTCOME_MAP, MIN_GROUP_SIZE

COLUMNS = ["name", "batch", "status", "industry", "subindustry", "team_size"]

def select_columns(df):
    """Keep only the columns the analysis uses."""
    return df[COLUMNS].copy()

def add_batch_columns(df):
    """Split 'batch' (e.g. 'Winter 2022') into 'batch_season' and 'batch_year'."""
    df[["batch_season", "batch_year"]] = df["batch"].str.extract(r"^(\w+) (\d{4})$")
    df["batch_year"] = df["batch_year"].astype("Int64")
    return df

def add_outcome(df):
    """Map status to Exit / Failed / Active using OUTCOME_MAP."""
    df["outcome"] = df["status"].map(OUTCOME_MAP)
    return df

def clean_companies(raw):
    """
    Turn the raw list of dicts into a clean DataFrame (one row per company).
    Runs the steps above, drops 'Unspecified' industry and rows with no batch year.
    """
    df = pd.DataFrame(raw)
    missing = set(COLUMNS) - set(df.columns)
    if missing:
        raise KeyError(f"Data is missing expected columns: {missing}")
    #call prior functions
    df = select_columns(df)
    df = add_batch_columns(df)
    df = add_outcome(df)
    df = df[df["industry"] != "Unspecified"]
    df = df.dropna(subset="batch_year")
    return df


def filter_years(df, start, end):
    """Keep companies whose batch_year is between start and end"""
    return df[df["batch_year"].between(start, end)]


def outcome_rates(df, by="industry", min_size=MIN_GROUP_SIZE):
    """
    Exit rate, failure rate and survival rate per group, plus the number of companies.
    Groups smaller than min_size are dropped because their rates are unreliable.
    """
    rates = pd.crosstab(df[by], df["outcome"], normalize="index").round(3)
    rates["n_companies"] = df[by].value_counts()
    rates["survival_rate"] = (1 - rates["Failed"]).round(3)
    rates = rates[rates["n_companies"] >= min_size]
    return rates.sort_values("Exit", ascending = False).reset_index()


def industry_year_matrix(df):
    """Exit rate for each industry x batch year (rows = industry, columns = year), have to pivot for the heatmap."""
    df = df.assign(is_exit=df["outcome"] == "Exit")
    return df.pivot_table(index="industry", columns="batch_year",
                      values="is_exit", aggfunc="mean").round(2)