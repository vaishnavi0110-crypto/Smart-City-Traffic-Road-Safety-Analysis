import csv

INPUT_FILE = "data/processed/accidents_feature_engineered.csv"
OUTPUT_FILE = "data/processed/dashboard_accidents_data.csv"

columns = [
    "CRASH_RECORD_ID",
    "CRASH_DATE",
    "CRASH_YEAR",
    "CRASH_MONTH",
    "CRASH_HOUR",
    "DAY_NAME",
    "IS_PEAK_HOUR",
    "DAY_TYPE",
    "TIME_PERIOD",
    "WEATHER_CONDITION",
    "WEATHER_CATEGORY",
    "LIGHTING_CONDITION",
    "FIRST_CRASH_TYPE",
    "TRAFFICWAY_TYPE",
    "ROADWAY_SURFACE_COND",
    "STREET_NAME",
    "SEVERITY_CATEGORY",
    "MOST_SEVERE_INJURY",
    "INJURIES_TOTAL",
    "INJURIES_FATAL",
    "LATITUDE",
    "LONGITUDE"
]

total = 0

with open(INPUT_FILE, "r", encoding="utf-8-sig", newline="") as source:
    reader = csv.DictReader(source)

    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="") as target:
        writer = csv.DictWriter(target, fieldnames=columns)
        writer.writeheader()

        for row in reader:
            writer.writerow({
                col: row.get(col, "")
                for col in columns
            })
            total += 1

            if total % 200000 == 0:
                print("Prepared records:", total)

print("=" * 60)
print("DASHBOARD DATASET CREATED")
print("=" * 60)
print("Total records:", total)
print("Total columns:", len(columns))
print("Saved:", OUTPUT_FILE)
