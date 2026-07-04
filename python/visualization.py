from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parent.parent

df = pd.read_csv(
    BASE_DIR / "data" / "cleaned_complaints.csv",
    low_memory=False
)

# Top 10 Products
top_products = df["product"].value_counts().head(10)

plt.figure(figsize=(10,6))
top_products.plot(kind="bar")

plt.title("Top 10 Complaint Products")
plt.xlabel("Product")
plt.ylabel("Number of Complaints")

plt.xticks(rotation=45, ha="right")

plt.tight_layout()

plt.savefig(BASE_DIR / "images" / "top_products.png")

plt.show()