import pandas as pd
from pathlib import Path

file = Path("data/processed/aligned/combined_daily_analysis.csv")
df = pd.read_csv(file)

print("=" * 70)
print("FINAL COMBINED DATASET VALIDATION")
print("=" * 70)

df["DATE"] = pd.to_datetime(df["DATE"], errors="coerce")

print("\nRows:", len(df))
print("Columns:", len(df.columns))
print("Unique dates:", df["DATE"].nunique())
print("Duplicate dates:", df["DATE"].duplicated().sum())
print("Invalid dates:", df["DATE"].isna().sum())

expected_dates = pd.date_range(
    "2024-06-11",
    "2026-04-30",
    freq="D"
)

actual_dates = set(df["DATE"].dropna())
missing_dates = sorted(set(expected_dates) - actual_dates)

print("\nMissing calendar dates in combined dataset:", len(missing_dates))
for date in missing_dates:
    print(date.date())

print("\nMissing values by column:")
print(df.isna().sum()[df.isna().sum() > 0].to_string())

print("\nDate sorting:", df["DATE"].is_monotonic_increasing)

print("\nFINAL VALIDATION COMPLETED")
print("=" * 70)
