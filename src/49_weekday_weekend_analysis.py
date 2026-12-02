import pandas as pd
from pathlib import Path

file = Path("data/processed/aligned/accidents_aligned.csv")
output = Path("data/processed/aligned/weekday_weekend_analysis.csv")

df = pd.read_csv(file)

df["CRASH_DATE"] = pd.to_datetime(
    df["CRASH_DATE"], errors="coerce"
)

df = df.dropna(subset=["CRASH_DATE"])

df["DATE"] = df["CRASH_DATE"].dt.date
df["DAY_NAME"] = df["CRASH_DATE"].dt.day_name()
df["DAY_TYPE"] = df["CRASH_DATE"].dt.dayofweek.map(
    lambda x: "Weekend" if x >= 5 else "Weekday"
)

# Calculate accidents for each individual date
daily = (
    df.groupby(["DATE", "DAY_NAME", "DAY_TYPE"])
    .size()
    .reset_index(name="ACCIDENT_COUNT")
)

# Compare actual daily averages
summary = (
    daily.groupby("DAY_TYPE")["ACCIDENT_COUNT"]
    .agg(
        AVERAGE_DAILY_ACCIDENTS="mean",
        MIN_DAILY_ACCIDENTS="min",
        MAX_DAILY_ACCIDENTS="max",
        NUMBER_OF_DAYS="count"
    )
    .reset_index()
)

daily.to_csv(output, index=False)

print("=" * 65)
print("CORRECTED WEEKDAY AND WEEKEND ANALYSIS")
print("=" * 65)

print("\nDaily accident summary:")
print(summary.round(2).to_string(index=False))

print("\nDay-wise average:")
print(
    daily.groupby("DAY_NAME")["ACCIDENT_COUNT"]
    .mean()
    .round(2)
    .sort_values(ascending=False)
    .to_string()
)

print("\nSaved:", output)
print("\nCORRECTED ANALYSIS COMPLETED")
print("=" * 65)
