"""Extract: get the YC company list from the yc-oss API, with caching and error handling."""
import json
import os
import time
import requests
from src.config import YC_URL, RAW_PATH, CACHE_MAX_AGE_HOURS, REQUEST_TIMEOUT


def cache_is_fresh(path, max_age_hours):
    """Return True if the cached file exists and is newer than max_age_hours."""
    if not os.path.exists(path):
        return False
    if (time.time() - os.path.getmtime(path)) / 3600 < max_age_hours:
        return True

def fetch_companies(url=YC_URL, cache_path=RAW_PATH,
                    max_age_hours=CACHE_MAX_AGE_HOURS, force_refresh=False):
    """
    Return the YC company list as a list of dicts. Use the local cache if it is fresh or otherwise downloads from the API and
    saves it to the cache. If the download fails but an older cache exists, falls back to it. If there is no cache at all, raises an error.
    """
    if not force_refresh and cache_is_fresh(cache_path, max_age_hours):
        print("Using cached data")
        with open(cache_path) as f:
            return json.load(f)
    try: #if there's no recent copy
        print("Downloading from API")
        response = requests.get(url, timeout=REQUEST_TIMEOUT)
        response.raise_for_status()

        data = response.json()
        if not data:                # in case there's an empty list
            raise ValueError("API returned no companies")

        with open(cache_path, "w") as f:     # save for next time
            json.dump(data, f)
        print(f"Downloaded {len(data)} companies and saved to {cache_path}")
        return data
      
    except (requests.RequestException, ValueError) as err: #falling back on old copy in case of error
        print(f"Download failed : {err}")
        if os.path.exists(cache_path):
            print("Using an old cached copy instead")
            with open(cache_path) as f:
                return json.load(f)
        raise RuntimeError("Could not download data and no cached copy exists") from err