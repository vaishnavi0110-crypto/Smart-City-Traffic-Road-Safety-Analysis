from pathlib import Path
import pandas as pd

folder = Path("data/processed/aligned")

datasets = {
    "ACCIDENTS": ("accidents_aligned.csv", "CRASH_DATE"),
    "TRAFFIC": ("traffic_aligned.csv", "date"),
    "WEATHER": ("weather_aligned.csv", "datetime"),
    "CONGESTION": ("congestion_aligned.csv", "date")
}

start = pd.Timestamp("2024-06-11")
end = pd.Timestamp("2026-04-30 23:59:59")

print("=" * 65)
print("ALIGNED DATASETS - FINAL VERIFICATION")
print("=" * 65)

for name, (filename, date_col) in datasets.items():
    path = folder / filename

    print(f"\n{name}")

    if not path.exists():
        print("FILE MISSING")
        continue

    rows = 0
    min_date = None
    max_date = None
    invalid_dates = 0
    outside_range = 0

    for chunk in pd.read_csv(path, chunksize=100000):
        rows += len(chunk)
        dates = pd.to_datetime(chunk[date_col], errors="coerce")

        invalid_dates += int(dates.isna().sum())

        valid = dates.dropna()
        if len(valid):
            chunk_min = valid.min()
            chunk_max = valid.max()

            min_date = chunk_min if min_date is None else min(min_date, chunk_min)
            max_date = chunk_max if max_date is None else max(max_date, chunk_max)

            outside_range += int(((valid < start) | (valid > end)).sum())

    print("Rows:", f"{rows:,}")
    print("Start:", min_date)
    print("End:", max_date)
    print("Invalid dates:", invalid_dates)
    print("Outside common period:", outside_range)

print("\n" + "=" * 65)
print("VERIFICATION COMPLETED")
print("=" * 65)
