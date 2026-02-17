import pandas as pd
from pathlib import Path

def load_raw_data(path:str | Path) -> pd.DataFrame:
    """Load raw data from a CSV file into a pandas DataFrame."""
    path = Path(path)
    df = pd.read_csv(path)
    return df