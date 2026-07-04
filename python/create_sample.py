import pandas as pd

print("Creating sample dataset...")

# Read only the first 100000 rows
df = pd.read_csv(
    "data/complaints.csv",
    nrows=100000,
    low_memory=False
)

df.to_csv("data/complaints_sample.csv", index=False)

print("Sample dataset created successfully!")
print(df.shape)