import pandas as pd

folder = "data/processed/aligned"

traffic = pd.read_csv(f"{folder}/daily_traffic_summary.csv")
weather = pd.read_csv(f"{folder}/daily_weather_summary.csv")
accidents = pd.read_csv(f"{folder}/daily_accident_summary.csv")

for df in [traffic, weather, accidents]:
    df["DATE"] = pd.to_datetime(df["DATE"])

all_dates = pd.date_range("2024-06-11", "2026-04-30", freq="D")

traffic_dates = set(traffic["DATE"])
missing = sorted(set(all_dates) - traffic_dates)

print("=" * 60)
print("TRAFFIC DATE COVERAGE CHECK")
print("=" * 60)
print("Expected calendar days:", len(all_dates))
print("Traffic days:", len(traffic_dates))
print("Weather days:", len(set(weather["DATE"])))
print("Accident days:", len(set(accidents["DATE"])))
print("\nMissing traffic dates:")

for date in missing:
    print(date.date())

print("\nCheck completed.")
print("=" * 60)
