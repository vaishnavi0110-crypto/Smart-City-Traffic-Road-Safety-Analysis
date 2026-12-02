import csv
from collections import defaultdict

INPUT_FILE = "data/processed/accidents_feature_engineered.csv"
OUTPUT_FILE = "data/processed/monthly_analysis.csv"

monthly = defaultdict(lambda: {
    "ACCIDENT_COUNT": 0,
    "TOTAL_INJURIES": 0,
    "TOTAL_FATALITIES": 0
})

with open(INPUT_FILE, "r", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        year = row.get("CRASH_YEAR", "").strip()
        month = row.get("CRASH_MONTH", "").strip()

        if not year or not month:
            continue

        try:
            key = f"{int(year):04d}-{int(month):02d}"
        except ValueError:
            continue

        monthly[key]["ACCIDENT_COUNT"] += 1

        try:
            monthly[key]["TOTAL_INJURIES"] += int(float(row["INJURIES_TOTAL"] or 0))
        except (ValueError, TypeError):
            pass

        try:
            monthly[key]["TOTAL_FATALITIES"] += int(float(row["INJURIES_FATAL"] or 0))
        except (ValueError, TypeError):
            pass

with open(OUTPUT_FILE, "w", encoding="utf-8", newline="") as file:
    fields = [
        "YEAR_MONTH",
        "ACCIDENT_COUNT",
        "TOTAL_INJURIES",
        "TOTAL_FATALITIES"
    ]

    writer = csv.DictWriter(file, fieldnames=fields)
    writer.writeheader()

    for key in sorted(monthly):
        writer.writerow({
            "YEAR_MONTH": key,
            **monthly[key]
        })

print("=" * 60)
print("MONTHLY ACCIDENT TREND ANALYSIS")
print("=" * 60)

for key in sorted(monthly):
    print(f"{key} | Accidents: {monthly[key]['ACCIDENT_COUNT']}")

print("\nSaved:", OUTPUT_FILE)
print("Total records:", sum(v["ACCIDENT_COUNT"] for v in monthly.values()))
