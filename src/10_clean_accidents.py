import pandas as pd
import os

input_file = "data/raw/Traffic_Crashes_-_Crashes_20261201.csv"
output_file = "data/processed/accidents_cleaned.csv"

os.makedirs("data/processed", exist_ok=True)

columns = [
    "CRASH_RECORD_ID",
    "CRASH_DATE",
    "POSTED_SPEED_LIMIT",
    "WEATHER_CONDITION",
    "LIGHTING_CONDITION",
    "FIRST_CRASH_TYPE",
    "TRAFFICWAY_TYPE",
    "ROADWAY_SURFACE_COND",
    "ROAD_DEFECT",
    "CRASH_TYPE",
    "STREET_NAME",
    "MOST_SEVERE_INJURY",
    "INJURIES_TOTAL",
    "INJURIES_FATAL",
    "CRASH_HOUR",
    "CRASH_DAY_OF_WEEK",
    "LATITUDE",
    "LONGITUDE"
]

chunksize = 100000
first_chunk = True
total_records = 0

print("=" * 60)
print("ACCIDENT DATA CLEANING")
print("=" * 60)

for chunk_no, chunk in enumerate(
    pd.read_csv(
        input_file,
        usecols=columns,
        chunksize=chunksize,
        low_memory=False
    ),
    start=1
):
    print(f"Processing chunk {chunk_no}...")

    chunk["CRASH_DATE"] = pd.to_datetime(
        chunk["CRASH_DATE"], errors="coerce"
    )

    numeric_cols = [
        "POSTED_SPEED_LIMIT", "INJURIES_TOTAL",
        "INJURIES_FATAL", "CRASH_HOUR",
        "CRASH_DAY_OF_WEEK", "LATITUDE", "LONGITUDE"
    ]

    for col in numeric_cols:
        chunk[col] = pd.to_numeric(chunk[col], errors="coerce")

    chunk = chunk.dropna(
        subset=["CRASH_RECORD_ID", "CRASH_DATE"]
    )

    chunk = chunk.drop_duplicates(subset=["CRASH_RECORD_ID"])

    chunk["CRASH_MONTH"] = chunk["CRASH_DATE"].dt.month
    chunk["CRASH_YEAR"] = chunk["CRASH_DATE"].dt.year
    chunk["DAY_NAME"] = chunk["CRASH_DATE"].dt.day_name()

    chunk["SEVERITY_GROUP"] = chunk["MOST_SEVERE_INJURY"].fillna(
        "UNKNOWN"
    )

    chunk.to_csv(
        output_file,
        mode="w" if first_chunk else "a",
        header=first_chunk,
        index=False
    )

    first_chunk = False
    total_records += len(chunk)

print("\n" + "=" * 60)
print("ACCIDENT CLEANING COMPLETED")
print("=" * 60)
print("Total cleaned accident records:", total_records)
print("Saved file:", output_file)
