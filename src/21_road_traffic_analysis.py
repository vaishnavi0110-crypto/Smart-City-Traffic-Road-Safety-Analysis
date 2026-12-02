import csv
from collections import defaultdict

INPUT_FILE = "data/processed/traffic_cleaned.csv"
OUTPUT_FILE = "data/processed/road_traffic_analysis.csv"

roads = defaultdict(lambda: {
    "RECORD_COUNT": 0,
    "TOTAL_VEHICLE_COUNT": 0
})

with open(INPUT_FILE, "r", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        road = row.get("roadname", "").strip().upper()

        if not road:
            continue

        try:
            vehicles = float(row.get("vehiclecount") or 0)
        except (ValueError, TypeError):
            continue

        roads[road]["RECORD_COUNT"] += 1
        roads[road]["TOTAL_VEHICLE_COUNT"] += vehicles

sorted_roads = sorted(
    roads.items(),
    key=lambda item: item[1]["TOTAL_VEHICLE_COUNT"],
    reverse=True
)

with open(OUTPUT_FILE, "w", encoding="utf-8", newline="") as file:
    fields = [
        "ROAD_NAME",
        "RECORD_COUNT",
        "TOTAL_VEHICLE_COUNT",
        "AVERAGE_VEHICLE_COUNT"
    ]

    writer = csv.DictWriter(file, fieldnames=fields)
    writer.writeheader()

    for road, values in sorted_roads:
        average = values["TOTAL_VEHICLE_COUNT"] / values["RECORD_COUNT"]

        writer.writerow({
            "ROAD_NAME": road,
            "RECORD_COUNT": values["RECORD_COUNT"],
            "TOTAL_VEHICLE_COUNT": round(values["TOTAL_VEHICLE_COUNT"], 2),
            "AVERAGE_VEHICLE_COUNT": round(average, 2)
        })

print("=" * 60)
print("ROAD-WISE TRAFFIC ANALYSIS")
print("=" * 60)

for road, values in sorted_roads[:20]:
    print(
        f"{road:30} | "
        f"Records: {values['RECORD_COUNT']} | "
        f"Total: {values['TOTAL_VEHICLE_COUNT']:.0f}"
    )

print("\nUnique roads:", len(roads))
print("Saved:", OUTPUT_FILE)
