import pandas as pd
from pathlib import Path

DATA_PATH = Path.home() / "airflow" / "data"

def transform_data():
    print("✅Transforming data...")
    df = pd.read_csv(DATA_PATH / "extracted.csv")


    df["price"] = (
    df["price"]
    .astype(str)
    .str.replace("€", "", regex=False)
    .astype(float)
)
    df["quantity"] = df["quantity"].astype(int)


    df["total"] = df["quantity"] * df["price"]

    summary = (
        df.groupby("product")["total"]
        .sum()
        .reset_index()
    )

    summary.to_csv(DATA_PATH / "transformed.csv", index=False)
