import pandas as pd
import os

input_file = "data/raw/Average_Daily_Traffic_Counts_20261201.csv"
output_file = "data/processed/traffic_cleaned.csv"

os.makedirs("data/processed", exist_ok=True)

chunksize = 100000
first_chunk = True
total_records = 0
total_vehicles = 0
vehicle_sum = 0
vehicle_count = 0

print("=" * 60)
print("TRAFFIC DATA CLEANING")
print("=" * 60)

for chunk_no, chunk in enumerate(
    pd.read_csv(input_file, chunksize=chunksize),
    start=1
):
    print(f"Processing chunk {chunk_no}...")

    chunk["timestamp"] = pd.to_datetime(
        chunk["timestamp"], errors="coerce"
    )

    chunk["vehiclecount"] = pd.to_numeric(
        chunk["vehiclecount"].astype(str).str.replace(",", "", regex=False),
        errors="coerce"
    )

    for col in [
        "startlat", "startlon", "midpointlat",
        "midpointlon", "endlat", "endlon"
    ]:
        chunk[col] = pd.to_numeric(chunk[col], errors="coerce")

    chunk["roadname"] = (
        chunk["roadname"].astype("string").str.strip().str.upper()
    )

    chunk["direction"] = chunk["direction"].astype("string").str.strip()

    chunk = chunk.dropna(
        subset=[
            "timestamp", "segmentid", "vehiclecount",
            "midpointlat", "midpointlon"
        ]
    )

    chunk = chunk[chunk["vehiclecount"] >= 0]

    chunk["date"] = chunk["timestamp"].dt.strftime("%Y-%m-%d")
    chunk["day_of_week"] = chunk["timestamp"].dt.day_name()
    chunk["month"] = chunk["timestamp"].dt.month

    chunk = chunk.drop_duplicates(subset=["recordid"])

    chunk.to_csv(
        output_file,
        mode="w" if first_chunk else "a",
        header=first_chunk,
        index=False
    )

    first_chunk = False
    total_records += len(chunk)
    vehicle_sum += chunk["vehiclecount"].sum()
    vehicle_count += chunk["vehiclecount"].count()

print("\n" + "=" * 60)
print("TRAFFIC CLEANING COMPLETED")
print("=" * 60)
print("Total cleaned records:", total_records)
print("Average vehicle count:", round(vehicle_sum / vehicle_count, 2))
print("Total vehicle count:", int(vehicle_sum))
print("Saved file:", output_file)
