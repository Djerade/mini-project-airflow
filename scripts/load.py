import pandas as pd
from sqlalchemy import create_engine
from pathlib import Path

DATA_PATH = Path.home() / "airflow" / "data"

def load_data():
    engine = create_engine(
        "postgresql+psycopg2://parfait:parfait@localhost:5432/airflow_db"
    )

    df = pd.read_csv(DATA_PATH / "transformed.csv")
    df.to_sql("sales_summary", engine, if_exists="replace", index=False)
