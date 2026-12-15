"""Save pipeline outputs as CSV files for the dashboard and other downstream use."""
import os

def save_csv(df, path):
    """Save a DataFrame to CSV, creating the folder if needed. Returns the path."""
    os.makedirs(os.path.dirname(path), exist_ok = True)
    df.to_csv(path, index = False)
    print(f"Saved {len(df)} rows to {path}")
    return path