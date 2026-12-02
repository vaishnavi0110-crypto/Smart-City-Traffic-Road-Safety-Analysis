import pandas as pd

file_path = "data/raw/Traffic_Crashes_-_Crashes_20261201.csv"

df = pd.read_csv(file_path, nrows=10, low_memory=False)

print("=" * 60)
print("CHICAGO ACCIDENT DATASET INSPECTION")
print("=" * 60)

print("\nShape (first 10 rows):", df.shape)
print("\nColumns:")
print(df.columns.tolist())

print("\nFirst 10 Records:")
print(df.head(10).to_string())

print("\nData Types:")
print(df.dtypes)

print("\nInspection Completed")
