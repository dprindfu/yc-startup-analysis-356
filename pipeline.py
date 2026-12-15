"""Run the full pipeline: extract -> transform -> load.

Usage (from the project's top folder):
    python pipeline.py            # uses cached data if it's fresh
    python pipeline.py --refresh  # forces a new download
"""
import sys

from src.config import CLEAN_PATH, RATES_PATH, DEFAULT_START_YEAR, DEFAULT_END_YEAR
from src.extract import fetch_companies
from src.transform import clean_companies, filter_years, outcome_rates
from src.load import save_csv


def main(force_refresh=False):
    """Fetch the YC data, clean it, compute outcome rates, and save both tables."""
    print("Step 1/3: Extract")
    raw = fetch_companies(force_refresh = force_refresh)
    print(len(raw))

    print("Step 2/3: Transform")
    companies = clean_companies(raw)
    mature = filter_years(companies, DEFAULT_START_YEAR, DEFAULT_END_YEAR)
    rates = outcome_rates(mature)

    print("Step 3/3: Load")
    save_csv(companies, CLEAN_PATH)
    save_csv(rates, RATES_PATH)
    print("Done. Outcome rates for", DEFAULT_START_YEAR, "-", DEFAULT_END_YEAR)
    print(rates)


if __name__ == "__main__":
    main(force_refresh="--refresh" in sys.argv)