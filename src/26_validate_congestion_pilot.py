import pandas as pd
from pathlib import Path

file_path = Path("data/raw/congestion_monthly/congestion_2024_06_pilot.csv")

df = pd.read_csv(file_path)

print("=" * 55)
print("CONGESTION PILOT - DATA QUALITY REPORT")
print("=" * 55)

print("\n1. DATASET DIMENSIONS")
print("Rows:", len(df))
print("Columns:", len(df.columns))

print("\n2. DATE COVERAGE")
df["date"] = pd.to_datetime(df["date"])
print("Start date:", df["date"].min())
print("End date:", df["date"].max())
print("Unique dates:", df["date"].nunique())

print("\n3. MISSING VALUES")
print(df.isnull().sum())

print("\n4. DUPLICATE RECORDS")
key_columns = ["date", "segment_id", "direction"]
print("Duplicate rows:", df.duplicated(subset=key_columns).sum())

print("\n5. SPEED SUMMARY (MPH)")
df["avg_speed_mph"] = pd.to_numeric(df["avg_speed_mph"], errors="coerce")
print(df["avg_speed_mph"].describe())

print("\n6. STREET SUMMARY")
print("Unique streets:", df["street"].nunique())
print("Unique segments:", df["segment_id"].nunique())

print("\n7. FIRST FIVE RECORDS")
print(df.head().to_string(index=False))

print("\n" + "=" * 55)
print("VALIDATION REPORT COMPLETED")
print("=" * 55)
