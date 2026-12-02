import pandas as pd

from collections import Counter

kpis = []

def add_kpi(dataset, metric, value, definition):
    kpis.append({
        "dataset": dataset,
        "metric": metric,
        "value": value,
        "definition": definition
    })

print("=" * 60)
print("SMART CITY - KPI GENERATION")
print("=" * 60)

# 1. ACCIDENT KPIs
print("\nProcessing accident data...")

accident_file = "data/processed/accidents_cleaned.csv"

total_crashes = 0
total_injuries = 0
total_fatalities = 0
speed_values = []
severity_counts = Counter()
peak_crashes = 0
hourly_crashes = Counter()
missing_coordinates = 0

columns = [
    "POSTED_SPEED_LIMIT",
    "MOST_SEVERE_INJURY",
    "INJURIES_TOTAL",
    "INJURIES_FATAL",
    "CRASH_HOUR",
    "LATITUDE",
    "LONGITUDE"
]

for chunk in pd.read_csv(accident_file, usecols=columns, chunksize=100000):
    total_crashes += len(chunk)

    total_injuries += pd.to_numeric(
        chunk["INJURIES_TOTAL"], errors="coerce"
    ).fillna(0).sum()

    total_fatalities += pd.to_numeric(
        chunk["INJURIES_FATAL"], errors="coerce"
    ).fillna(0).sum()

    speeds = pd.to_numeric(chunk["POSTED_SPEED_LIMIT"], errors="coerce")
    speed_values.extend(speeds.dropna().tolist())

    severity_counts.update(
        chunk["MOST_SEVERE_INJURY"].fillna("UNKNOWN").astype(str).str.upper()
    )

    hours = pd.to_numeric(chunk["CRASH_HOUR"], errors="coerce")
    valid_hours = hours.dropna().astype(int)

    hourly_crashes.update(valid_hours.tolist())
    peak_crashes += valid_hours.between(7, 9).sum()
    peak_crashes += valid_hours.between(16, 18).sum()

    missing_coordinates += (
        chunk["LATITUDE"].isna() | chunk["LONGITUDE"].isna()
    ).sum()

add_kpi("Accidents", "Total Crashes", total_crashes, "Number of cleaned crash records")
add_kpi("Accidents", "Total Injuries", round(total_injuries, 0), "Sum of reported injuries")
add_kpi("Accidents", "Total Fatalities", round(total_fatalities, 0), "Sum of reported fatal injuries")
add_kpi("Accidents", "Average Posted Speed Limit", round(pd.Series(speed_values).mean(), 2), "Average posted speed limit; not measured vehicle speed")
add_kpi("Accidents", "Peak Hour Crash Count", int(peak_crashes), "Crashes during 7-9 AM and 4-6 PM")
add_kpi("Accidents", "Peak Hour Share Percent", round(peak_crashes / total_crashes * 100, 2), "Share of crashes during defined peak hours")
add_kpi("Accidents", "Missing Coordinate Records", int(missing_coordinates), "Records without latitude or longitude")

for severity, count in severity_counts.items():
    add_kpi("Accidents", f"Severity - {severity}", count, "Crash records by most severe injury category")

print("Accident KPIs completed.")

# 2. TRAFFIC KPIs
print("\nProcessing traffic data...")

traffic_file = "data/processed/traffic_cleaned.csv"

traffic_records = 0
vehicle_total = 0
vehicle_count_records = 0
segment_ids = set()

for chunk in pd.read_csv(
    traffic_file,
    usecols=["segmentid", "vehiclecount"],
    chunksize=100000
):
    traffic_records += len(chunk)

    counts = pd.to_numeric(
        chunk["vehiclecount"].astype(str).str.replace(",", "", regex=False),
        errors="coerce"
    ).dropna()

    vehicle_total += counts.sum()
    vehicle_count_records += counts.count()
    segment_ids.update(chunk["segmentid"].dropna().astype(str).unique())

average_vehicle_count = (
    vehicle_total / vehicle_count_records
    if vehicle_count_records else 0
)

add_kpi("Traffic", "Traffic Segment Records", traffic_records, "Number of cleaned segment-level daily records")
add_kpi("Traffic", "Unique Traffic Segments", len(segment_ids), "Distinct segment IDs")
add_kpi("Traffic", "Average Segment Vehicle Count", round(average_vehicle_count, 2), "Average daily vehicle count per segment; source describes a rolling 30-day average")
add_kpi("Traffic", "Sum of Segment Vehicle Counts", round(vehicle_total, 0), "Sum across segment records; not a unique citywide vehicle total")

print("Traffic KPIs completed.")

# 3. WEATHER KPIs
print("\nProcessing weather data...")

weather = pd.read_csv("data/processed/chicago_weather_cleaned.csv")

for col in [
    "temperature_c",
    "humidity_percent",
    "precipitation_mm",
    "wind_speed_mph"
]:
    weather[col] = pd.to_numeric(weather[col], errors="coerce")

add_kpi("Weather", "Weather Hourly Records", len(weather), "Number of hourly weather observations")
add_kpi("Weather", "Average Temperature Celsius", round(weather["temperature_c"].mean(), 2), "Average hourly temperature")
add_kpi("Weather", "Average Humidity Percent", round(weather["humidity_percent"].mean(), 2), "Average relative humidity")
add_kpi("Weather", "Total Precipitation MM", round(weather["precipitation_mm"].sum(), 2), "Sum of hourly precipitation")
add_kpi("Weather", "Average Wind Speed MPH", round(weather["wind_speed_mph"].mean(), 2), "Average hourly wind speed")

# SAVE KPI FILE
output_file = "data/processed/traffic_safety_kpis.csv"

pd.DataFrame(kpis).to_csv(output_file, index=False)

print("\n" + "=" * 60)
print("KPI GENERATION COMPLETED")
print("=" * 60)
print("Total KPI metrics:", len(kpis))
print("Saved:", output_file)
print("\nKPI PREVIEW:")
print(pd.DataFrame(kpis).to_string(index=False))
