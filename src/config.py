""" Settings used across my pipeline and dashboard """

YC_URL = "https://yc-oss.github.io/api/companies/all.json"

RAW_PATH = "data/yc_companies.json"
CLEAN_PATH = "data/companies_clean.csv"
RATES_PATH = "data/outcome_rates.csv"

CACHE_MAX_AGE_HOURS = 24
REQUEST_TIMEOUT = 30

DEFAULT_START_YEAR = 2010     #earlier batches are too small
DEFAULT_END_YEAR = 2018       #later companies haven't had time to exit or fail- 8 years seems like enough
MIN_GROUP_SIZE = 30           #too small of groups don't offer large enough sample size

OUTCOME_MAP = {"Acquired": "Exit", "Public": "Exit", "Inactive": "Failed", "Active": "Active"}