import pandas as pd

file = "data/processed/aligned/congestion_aligned.csv"

df = pd.read_csv(file, nrows=5)

print("=" * 65)
print("CONGESTION DATASET SCHEMA")
print("=" * 65)

print("\nColumns:")
for col in df.columns:
    print("-", col)

print("\nFirst 5 rows:")
print(df.to_string(index=False))

print("\nData types:")
print(df.dtypes)

print("=" * 65)
