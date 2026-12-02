import pandas as pd
from pathlib import Path

file = Path("data/processed/aligned/combined_daily_analysis.csv")
df = pd.read_csv(file)

print("=" * 70)
print("CORRELATION ANALYSIS - DATA INSPECTION")
print("=" * 70)

print("\nDataset shape:", df.shape)

print("\nColumn names and data types:")
print(df.dtypes.to_string())

print("\nNumerical columns:")
print(df.select_dtypes(include="number").columns.tolist())

print("\nDescriptive statistics:")
print(df.describe().round(2).to_string())

print("\nInspection completed.")
print("=" * 70)
