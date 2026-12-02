import csv
from collections import defaultdict

INPUT_FILE = "data/processed/accidents_feature_engineered.csv"
OUTPUT_FILE = "data/processed/hourly_traffic_analysis.csv"

hourly = defaultdict(lambda: {
    "ACCIDENT_COUNT": 0,
    "TOTAL_INJURIES": 0,
    "TOTAL_FATALITIES": 0
})

with open(INPUT_FILE, "r", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        try:
            hour = int(row["CRASH_HOUR"])
        except (ValueError, TypeError):
            continue

        if not 0 <= hour <= 23:
            continue

        hourly[hour]["ACCIDENT_COUNT"] += 1

        try:
            hourly[hour]["TOTAL_INJURIES"] += int(float(row["INJURIES_TOTAL"] or 0))
        except (ValueError, TypeError):
            pass

        try:
            hourly[hour]["TOTAL_FATALITIES"] += int(float(row["INJURIES_FATAL"] or 0))
        except (ValueError, TypeError):
            pass

with open(OUTPUT_FILE, "w", encoding="utf-8", newline="") as file:
    fields = [
        "HOUR",
        "ACCIDENT_COUNT",
        "TOTAL_INJURIES",
        "TOTAL_FATALITIES"
    ]

    writer = csv.DictWriter(file, fieldnames=fields)
    writer.writeheader()

    for hour in range(24):
        values = hourly[hour]
        writer.writerow({
            "HOUR": hour,
            "ACCIDENT_COUNT": values["ACCIDENT_COUNT"],
            "TOTAL_INJURIES": values["TOTAL_INJURIES"],
            "TOTAL_FATALITIES": values["TOTAL_FATALITIES"]
        })

print("=" * 65)
print("HOURLY TRAFFIC ANALYSIS")
print("=" * 65)

for hour in range(24):
    print(
        f"{hour:02d}:00 | "
        f"Accidents: {hourly[hour]['ACCIDENT_COUNT']}"
    )

print("\nSaved:", OUTPUT_FILE)
print("Total accident records analyzed:",
      sum(v["ACCIDENT_COUNT"] for v in hourly.values()))
