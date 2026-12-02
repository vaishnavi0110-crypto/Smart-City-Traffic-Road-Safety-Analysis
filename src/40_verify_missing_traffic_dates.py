import pandas as pd

file = "data/processed/aligned/traffic_aligned.csv"
target_dates = ["2025-09-27", "2025-10-20"]

found = {date: 0 for date in target_dates}

for chunk in pd.read_csv(file, chunksize=100000):
    dates = pd.to_datetime(chunk["date"], errors="coerce")

    for date in target_dates:
        found[date] += int(
            (dates.dt.strftime("%Y-%m-%d") == date).sum()
        )

print("=" * 60)
print("ORIGINAL TRAFFIC DATA - MISSING DATE VERIFICATION")
print("=" * 60)

for date, count in found.items():
    print(date, ":", count, "records")

print("=" * 60)
