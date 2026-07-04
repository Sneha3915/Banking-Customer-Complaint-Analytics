from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_FILE = BASE_DIR / "data" / "complaints.csv"
OUTPUT_FILE = BASE_DIR / "data" / "complaints_sample.csv"

print("Loading random sample...")

# Read only required columns (optional optimization)
df = pd.read_csv(DATA_FILE, low_memory=False)

# Randomly sample 100000 rows
sample_df = df.sample(n=100000, random_state=42)

# Save
sample_df.to_csv(OUTPUT_FILE, index=False)

print("Random sample created!")
print(sample_df.shape)