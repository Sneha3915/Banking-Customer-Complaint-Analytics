import pandas as pd

# Load the dataset
df = pd.read_csv("data/complaints.csv")

print("=" * 60)
print("BANKING CUSTOMER COMPLAINT DATASET")
print("=" * 60)

# First 5 rows
print("\nFirst 5 Rows")
print(df.head())

# Dataset shape
print("\nDataset Shape")
print(df.shape)

# Column names
print("\nColumn Names")
print(df.columns.tolist())

# Data types
print("\nData Types")
print(df.dtypes)

# Missing values
print("\nMissing Values")
print(df.isnull().sum())

# Summary statistics
print("\nSummary Statistics")
print(df.describe(include="all"))