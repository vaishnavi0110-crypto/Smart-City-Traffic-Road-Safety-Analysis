import pandas as pd
from pathlib import Path

source = Path("data/processed/traffic_cleaned.csv")
output = Path("data/processed/dashboard_vehicle_traffic.csv")

df = pd.read_csv(source, low_memory=False)

df["date"] = pd.to_datetime(df["date"], errors="coerce")
df["vehiclecount"] = pd.to_numeric(df["vehiclecount"], errors="coerce")

result = (
    df.dropna(subset=["date", "roadname", "vehiclecount"])
    .groupby(["date", "roadname"], as_index=False)
    .agg(
        average_segment_vehicle_count=("vehiclecount", "mean"),
        maximum_segment_vehicle_count=("vehiclecount", "max"),
        segment_observations=("segmentid", "nunique")
    )
)

result["year"] = result["date"].dt.year
result["month"] = result["date"].dt.month
result["month_name"] = result["date"].dt.strftime("%b")
result["day_name"] = result["date"].dt.day_name()

result.to_csv(output, index=False)

print("DASHBOARD VEHICLE DATA CREATED")
print("File:", output)
print("Rows:", len(result))
print("Unique roads:", result["roadname"].nunique())
print("Date range:", result["date"].min(), "to", result["date"].max())
print("\nSAMPLE:")
print(result.head().to_string(index=False))
print("\nFILE SIZE MB:", round(output.stat().st_size / (1024 * 1024), 2))
