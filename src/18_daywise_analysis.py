import csv
from collections import defaultdict

INPUT_FILE = "data/processed/accidents_feature_engineered.csv"
OUTPUT_FILE = "data/processed/daywise_analysis.csv"

days = defaultdict(lambda: {
    "ACCIDENT_COUNT": 0,
    "TOTAL_INJURIES": 0,
    "TOTAL_FATALITIES": 0
})

with open(INPUT_FILE, "r", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        day = row.get("DAY_NAME", "UNKNOWN").strip().upper()
        if not day:
            day = "UNKNOWN"

        days[day]["ACCIDENT_COUNT"] += 1

        try:
            days[day]["TOTAL_INJURIES"] += int(float(row["INJURIES_TOTAL"] or 0))
        except (ValueError, TypeError):
            pass

        try:
            days[day]["TOTAL_FATALITIES"] += int(float(row["INJURIES_FATAL"] or 0))
        except (ValueError, TypeError):
            pass

day_order = [
    "MONDAY", "TUESDAY", "WEDNESDAY",
    "THURSDAY", "FRIDAY", "SATURDAY", "SUNDAY"
]

with open(OUTPUT_FILE, "w", encoding="utf-8", newline="") as file:
    fields = [
        "DAY_NAME",
        "ACCIDENT_COUNT",
        "TOTAL_INJURIES",
        "TOTAL_FATALITIES"
    ]

    writer = csv.DictWriter(file, fieldnames=fields)
    writer.writeheader()

    for day in day_order:
        values = days[day]
        writer.writerow({
            "DAY_NAME": day,
            "ACCIDENT_COUNT": values["ACCIDENT_COUNT"],
            "TOTAL_INJURIES": values["TOTAL_INJURIES"],
            "TOTAL_FATALITIES": values["TOTAL_FATALITIES"]
        })

print("=" * 60)
print("DAY-WISE ACCIDENT ANALYSIS")
print("=" * 60)

for day in day_order:
    print(f"{day:12} | Accidents: {days[day]['ACCIDENT_COUNT']}")

print("\nSaved:", OUTPUT_FILE)
print("Total records:", sum(v["ACCIDENT_COUNT"] for v in days.values()))
