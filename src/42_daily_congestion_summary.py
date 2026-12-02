import pandas as pd
from pathlib import Path

input_file = Path("data/processed/aligned/congestion_aligned.csv")
output_file = Path("data/processed/aligned/daily_congestion_summary.csv")

print("=" * 65)
print("DAILY CONGESTION SUMMARY")
print("=" * 65)

df = pd.read_csv(input_file)

df["date"] = pd.to_datetime(df["date"], errors="coerce")
df["avg_speed_mph"] = pd.to_numeric(
    df["avg_speed_mph"], errors="coerce"
)

df = df.dropna(subset=["date", "avg_speed_mph"])
df["DATE"] = df["date"].dt.strftime("%Y-%m-%d")

daily = (
    df.groupby("DATE")
    .agg(
        SEGMENT_OBSERVATIONS=("observation_count", "sum"),
        UNIQUE_SEGMENTS=("segment_id", "nunique"),
        UNIQUE_STREETS=("street", "nunique"),
        AVG_ESTIMATED_SPEED_MPH=("avg_speed_mph", "mean"),
        MIN_ESTIMATED_SPEED_MPH=("avg_speed_mph", "min"),
        MAX_ESTIMATED_SPEED_MPH=("avg_speed_mph", "max"),
    )
    .reset_index()
)

daily.to_csv(output_file, index=False)

print("\nTotal source records:", len(df))
print("Daily summary records:", len(daily))
print("Date range:", daily["DATE"].min(), "to", daily["DATE"].max())

print("\nMissing calendar dates are not filled with zero.")
print("\nFirst 5 rows:")
print(daily.head().to_string(index=False))

print("\nSaved:", output_file)
print("\nDAILY CONGESTION SUMMARY COMPLETED")
print("=" * 65)
