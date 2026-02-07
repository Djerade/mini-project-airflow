import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data"

def load_data():
    input_file = DATA_PATH / "transformed.csv"
    output_file = DATA_PATH / "final_sales.csv"

    if not input_file.exists():
        raise FileNotFoundError(f"{input_file} n'existe pas")

    df = pd.read_csv(input_file)

    df.to_csv(output_file, index=False)

    print("✅ Données chargées avec succès")
