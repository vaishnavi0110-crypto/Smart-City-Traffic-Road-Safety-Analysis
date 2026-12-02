import csv
import os

INPUT_FILE = "data/processed/accidents_cleaned.csv"
OUTPUT_FILE = "data/processed/accidents_feature_engineered.csv"

def get_time_period(hour):
    if 5 <= hour < 12:
        return "MORNING"
    elif 12 <= hour < 17:
        return "AFTERNOON"
    elif 17 <= hour < 21:
        return "EVENING"
    return "NIGHT"

def get_weather_category(weather):
    value = (weather or "").strip().upper()

    if not value:
        return "UNKNOWN"
    elif "CLEAR" in value:
        return "CLEAR"
    elif "RAIN" in value or "DRIZZLE" in value:
        return "RAIN"
    elif "SNOW" in value or "SLEET" in value:
        return "SNOW"
    elif "FOG" in value or "MIST" in value:
        return "FOG"
    elif "WIND" in value:
        return "WIND"
    else:
        return "OTHER"

def get_severity_category(severity):
    value = (severity or "").strip().upper()

    if value in {"FATAL", "INCAPACITATING INJURY"}:
        return "SEVERE"
    elif value in {
        "NO INDICATION OF INJURY",
        "NONINCAPACITATING INJURY",
        "REPORTED, NOT EVIDENT"
    }:
        return "NON-SEVERE"
    return "UNKNOWN"

print("=" * 65)
print("SMART CITY FEATURE ENGINEERING")
print("=" * 65)

os.makedirs("data/processed", exist_ok=True)

total_records = 0

with open(INPUT_FILE, "r", encoding="utf-8-sig", newline="") as source:
    reader = csv.DictReader(source)

    new_columns = [
        "IS_PEAK_HOUR",
        "DAY_TYPE",
        "TIME_PERIOD",
        "WEATHER_CATEGORY",
        "SEVERITY_CATEGORY"
    ]

    fieldnames = reader.fieldnames + new_columns

    with open(OUTPUT_FILE, "w", encoding="utf-8-sig", newline="") as destination:
        writer = csv.DictWriter(destination, fieldnames=fieldnames)
        writer.writeheader()

        for row in reader:
            try:
                hour = int(float(row.get("CRASH_HOUR") or 0))
            except (ValueError, TypeError):
                hour = -1

            try:
                day = int(float(row.get("CRASH_DAY_OF_WEEK") or 0))
            except (ValueError, TypeError):
                day = 0

            # Peak hours: 7-9 AM and 4-6 PM
            if 7 <= hour <= 9 or 16 <= hour <= 18:
                row["IS_PEAK_HOUR"] = "PEAK"
            else:
                row["IS_PEAK_HOUR"] = "OFF-PEAK"

            # Chicago day coding: 1 = Sunday, 7 = Saturday
            if day in (1, 7):
                row["DAY_TYPE"] = "WEEKEND"
            elif 2 <= day <= 6:
                row["DAY_TYPE"] = "WEEKDAY"
            else:
                row["DAY_TYPE"] = "UNKNOWN"

            if 0 <= hour <= 23:
                row["TIME_PERIOD"] = get_time_period(hour)
            else:
                row["TIME_PERIOD"] = "UNKNOWN"

            row["WEATHER_CATEGORY"] = get_weather_category(
                row.get("WEATHER_CONDITION")
            )

            row["SEVERITY_CATEGORY"] = get_severity_category(
                row.get("MOST_SEVERE_INJURY")
            )

            writer.writerow(row)
            total_records += 1

            if total_records % 200000 == 0:
                print("Processed records:", total_records)

print("\nFEATURE ENGINEERING COMPLETED")
print("Total records:", total_records)
print("New columns:", ", ".join(new_columns))
print("Saved file:", OUTPUT_FILE)
