import csv
from collections import defaultdict

INPUT_FILE = "data/processed/accidents_feature_engineered.csv"
OUTPUT_FILE = "data/processed/weather_analysis.csv"

weather_data = defaultdict(lambda: {
    "ACCIDENT_COUNT": 0,
    "TOTAL_INJURIES": 0,
    "TOTAL_FATALITIES": 0
})

with open(INPUT_FILE, "r", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        weather = row.get("WEATHER_CATEGORY", "UNKNOWN").strip().upper()
        if not weather:
            weather = "UNKNOWN"

        weather_data[weather]["ACCIDENT_COUNT"] += 1

        try:
            weather_data[weather]["TOTAL_INJURIES"] += int(float(row["INJURIES_TOTAL"] or 0))
        except (ValueError, TypeError):
            pass

        try:
            weather_data[weather]["TOTAL_FATALITIES"] += int(float(row["INJURIES_FATAL"] or 0))
        except (ValueError, TypeError):
            pass

with open(OUTPUT_FILE, "w", encoding="utf-8", newline="") as file:
    fields = [
        "WEATHER_CATEGORY",
        "ACCIDENT_COUNT",
        "TOTAL_INJURIES",
        "TOTAL_FATALITIES"
    ]

    writer = csv.DictWriter(file, fieldnames=fields)
    writer.writeheader()

    for weather, values in sorted(
        weather_data.items(),
        key=lambda item: item[1]["ACCIDENT_COUNT"],
        reverse=True
    ):
        writer.writerow({
            "WEATHER_CATEGORY": weather,
            **values
        })

print("=" * 60)
print("WEATHER-WISE ACCIDENT ANALYSIS")
print("=" * 60)

for weather, values in sorted(
    weather_data.items(),
    key=lambda item: item[1]["ACCIDENT_COUNT"],
    reverse=True
):
    print(f"{weather:12} | Accidents: {values['ACCIDENT_COUNT']}")

print("\nSaved:", OUTPUT_FILE)
print("Total records:", sum(v["ACCIDENT_COUNT"] for v in weather_data.values()))
