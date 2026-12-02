import pandas as pd
from pathlib import Path

datasets = {
    "ACCIDENTS": ("data/processed/accidents_cleaned.csv", "CRASH_DATE"),
    "TRAFFIC": ("data/processed/traffic_cleaned.csv", "date"),
    "WEATHER": ("data/processed/chicago_weather_cleaned.csv", "datetime"),
    "CONGESTION_JUNE": ("data/raw/congestion_monthly/congestion_2024_06_pilot.csv", "date"),
    "CONGESTION_JULY": ("data/raw/congestion_monthly/congestion_2024_07.csv", "date"),
}

print("=" * 65)
print("SMART CITY - DATASET DATE RANGE VERIFICATION")
print("=" * 65)

for name, (file, column) in datasets.items():
    path = Path(file)
    print(f"\n{name}")

    if not path.exists():
        print("File not found:", file)
        continue

    min_date = None
    max_date = None
    total_rows = 0

    for chunk in pd.read_csv(path, usecols=[column], chunksize=100000):
        dates = pd.to_datetime(chunk[column], errors="coerce").dropna()

        if len(dates):
            chunk_min = dates.min()
            chunk_max = dates.max()

            min_date = chunk_min if min_date is None else min(min_date, chunk_min)
            max_date = chunk_max if max_date is None else max(max_date, chunk_max)

        total_rows += len(chunk)

    print("Start date:", min_date)
    print("End date:", max_date)
    print("Rows:", f"{total_rows:,}")

print("\n" + "=" * 65)
print("DATE RANGE CHECK COMPLETED")
print("=" * 65)
