import pandas as pd
from pathlib import Path

folder = Path("data/processed/aligned")

files = {
    "ACCIDENTS": "daily_accident_summary.csv",
    "WEATHER": "daily_weather_summary.csv",
    "TRAFFIC": "daily_traffic_summary.csv",
    "CONGESTION": "daily_congestion_summary.csv",
}

print("=" * 70)
print("FOUR DATASETS - DAILY SUMMARY VERIFICATION")
print("=" * 70)

for name, filename in files.items():
    path = folder / filename
    df = pd.read_csv(path)

    dates = pd.to_datetime(df["DATE"], errors="coerce").dropna()
    print(f"\n{name}")
    print("-" * 40)
    print("Records:", len(df))
    print("Start date:", dates.min().date())
    print("End date:", dates.max().date())
    print("Missing values:", int(df.isna().sum().sum()))
    print("Duplicate dates:", int(df["DATE"].duplicated().sum()))

print("\nVERIFICATION COMPLETED")
print("=" * 70)
