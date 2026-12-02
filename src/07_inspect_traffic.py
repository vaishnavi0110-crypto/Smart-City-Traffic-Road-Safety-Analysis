import pandas as pd

file_path = "data/raw/Average_Daily_Traffic_Counts_20261201.csv"

df = pd.read_csv(file_path, nrows=10)

print("=" * 60)
print("TRAFFIC DATASET INSPECTION")
print("=" * 60)

print("\nColumns:")
print(df.columns.tolist())

print("\nFirst 10 Records:")
print(df.to_string(index=False))

print("\nData Types:")
print(df.dtypes)

print("\nInspection Completed")
