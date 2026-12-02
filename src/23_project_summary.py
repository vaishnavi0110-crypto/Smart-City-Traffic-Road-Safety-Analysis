import csv
import os

BASE = "data/processed"
REPORT = "reports/project_summary.txt"

def count_csv_rows(path):
    with open(path, "r", encoding="utf-8-sig", newline="") as f:
        return sum(1 for _ in csv.DictReader(f))

files = {
    "Cleaned Accidents": "accidents_cleaned.csv",
    "Feature Engineered Accidents": "accidents_feature_engineered.csv",
    "Cleaned Traffic": "traffic_cleaned.csv",
    "Cleaned Weather": "chicago_weather_cleaned.csv",
    "Hourly Analysis": "hourly_traffic_analysis.csv",
    "Day-wise Analysis": "daywise_analysis.csv",
    "Weather Analysis": "weather_analysis.csv",
    "Monthly Analysis": "monthly_analysis.csv",
    "Road Traffic Analysis": "road_traffic_analysis.csv",
    "Dashboard Dataset": "dashboard_accidents_data.csv",
    "Road Risk Analysis": "road_risk_analysis.csv",
    "KPI Summary": "traffic_safety_kpis.csv"
}

lines = []
lines.append("=" * 65)
lines.append("SMART CITY TRAFFIC ANALYTICS - PROJECT SUMMARY")
lines.append("=" * 65)
lines.append("")

for label, filename in files.items():
    path = os.path.join(BASE, filename)

    if os.path.exists(path):
        rows = count_csv_rows(path)
        lines.append(f"{label}: {rows:,} records")
    else:
        lines.append(f"{label}: FILE NOT FOUND")

lines.append("")
lines.append("MACHINE LEARNING")
lines.append("-" * 65)

for filename in [
    "ml_model_results.txt",
    "ml_balanced_results.txt"
]:
    path = os.path.join("reports", filename)

    if os.path.exists(path):
        lines.append("")
        lines.append(filename.upper())

        with open(path, "r", encoding="utf-8") as f:
            lines.extend(f.read().splitlines())

lines.append("")
lines.append("PROJECT NOTE")
lines.append("-" * 65)
lines.append("Accident counts represent recorded crash records.")
lines.append("Traffic vehicle counts are rolling 30-day segment averages.")
lines.append("Posted speed limit is not measured vehicle speed.")
lines.append("Road risk is a project-defined screening threshold.")
lines.append("Weather coverage is limited to June 2024-April 2026.")
lines.append("ML classification is retrospective, not live prediction.")

os.makedirs("reports", exist_ok=True)

with open(REPORT, "w", encoding="utf-8") as f:
    f.write("\n".join(lines))

print("\n".join(lines))
print("\nSaved:", REPORT)
