from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent

df = pd.read_csv(BASE_DIR / "data" / "cleaned_complaints.csv", low_memory=False)

print(df.columns.tolist())