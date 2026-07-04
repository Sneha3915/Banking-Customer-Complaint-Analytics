from pathlib import Path
import pandas as pd

# ----------------------------
# Project Paths
# ----------------------------
BASE_DIR = Path(__file__).resolve().parent.parent

DATA_FILE = BASE_DIR / "data" / "complaints_sample.csv"
OUTPUT_FILE = BASE_DIR / "data" / "cleaned_complaints.csv"

print("Loading dataset...")

df = pd.read_csv(DATA_FILE, low_memory=False)

print(f"\nOriginal Shape: {df.shape}")

# ----------------------------
# Remove duplicate rows
# ----------------------------
duplicates = df.duplicated().sum()
print(f"\nDuplicate Rows: {duplicates}")

df = df.drop_duplicates()

# ----------------------------
# Convert date columns
# ----------------------------
df["Date received"] = pd.to_datetime(df["Date received"], errors="coerce")
df["Date sent to company"] = pd.to_datetime(df["Date sent to company"], errors="coerce")

# Rename column to remove '?'
df.rename(columns={"timely_response?": "timely_response"}, inplace=True)

# ----------------------------
# Rename columns
# ----------------------------
df.columns = (
    df.columns
      .str.strip()
      .str.lower()
      .str.replace(" ", "_", regex=False)
      .str.replace("-", "_", regex=False)
      .str.replace("?", "", regex=False)
)

# ----------------------------
# Fill missing values
# ----------------------------
df["state"] = df["state"].fillna("Unknown")
df["zip_code"] = df["zip_code"].fillna("Unknown")
df["company_response_to_consumer"] = df["company_response_to_consumer"].fillna("No Response")

# ----------------------------
# Missing Values After Cleaning
# ----------------------------
print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

# ----------------------------
# Save cleaned dataset
# ----------------------------
df.to_csv(OUTPUT_FILE, index=False)

print("\nCleaning completed successfully!")
print(f"Final Shape: {df.shape}")
print(f"Saved to: {OUTPUT_FILE}")