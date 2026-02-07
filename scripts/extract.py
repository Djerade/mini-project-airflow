import pandas as pd
from pathlib import Path

DATA_PATH = Path.home() / "airflow" / "data"

def extract_data():
    print("✅Extracting data...")
    df = pd.read_csv(DATA_PATH / "sales.csv")
    df.to_csv(DATA_PATH / "extracted.csv", index=False)
