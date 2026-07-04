from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent

df = pd.read_csv(
    BASE_DIR / "data" / "cleaned_complaints.csv",
    low_memory=False
)

print("=" * 60)
print("TOP 10 PRODUCTS")
print("=" * 60)
print(df["product"].value_counts().head(10))

print("\n" + "=" * 60)
print("TOP 10 COMPANIES")
print("=" * 60)
print(df["company"].value_counts().head(10))

print("\n" + "=" * 60)
print("TOP 10 STATES")
print("=" * 60)
print(df["state"].value_counts().head(10))