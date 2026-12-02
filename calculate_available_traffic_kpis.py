import pandas as pd
import numpy as np

# 1. Traffic count analysis
traffic_path = "data/processed/traffic_cleaned.csv"

traffic_rows = 0
vehicle_sum = 0
vehicle_count = 0
date_values = set()
hour_available = False

for chunk in pd.read_csv(traffic_path, chunksize=100000):
    traffic_rows += len(chunk)

    v = pd.to_numeric(chunk["vehiclecount"], errors="coerce")
    vehicle_sum += v.sum()
    vehicle_count += v.notna().sum()

    date_values.update(chunk["date"].dropna().astype(str).unique())

    if "hour" in chunk.columns or "hour_of_day" in chunk.columns:
        hour_available = True

print("\n========== TRAFFIC COUNT KPIs ==========")
print("Segment records:", traffic_rows)
print("Valid vehicle count observations:", vehicle_count)
print("Sum of segment vehicle counts:", round(vehicle_sum, 2))
print("Average segment vehicle count:", round(vehicle_sum / vehicle_count, 2))
print("Distinct dates:", len(date_values))
print("Hourly field available:", hour_available)

# 2. Congestion speed and estimated travel time
congestion_path = "data/processed/aligned/congestion_aligned.csv"

rows = 0
valid_speed_count = 0
speed_sum = 0
valid_time_count = 0
travel_time_sum = 0
zero_speed_count = 0

for chunk in pd.read_csv(congestion_path, chunksize=100000):
    rows += len(chunk)

    speed = pd.to_numeric(chunk["avg_speed_mph"], errors="coerce")
    length = pd.to_numeric(chunk["segment_length_miles"], errors="coerce")

    valid = speed.notna() & (speed > 0)
    speed_sum += speed[valid].sum()
    valid_speed_count += valid.sum()
    zero_speed_count += (speed == 0).sum()

    valid_time = valid & length.notna() & (length > 0)
    estimated_minutes = (length[valid_time] / speed[valid_time]) * 60

    travel_time_sum += estimated_minutes.sum()
    valid_time_count += len(estimated_minutes)

print("\n========== CONGESTION KPIs ==========")
print("Congestion records:", rows)
print("Valid positive speed observations:", valid_speed_count)
print("Average estimated segment speed (MPH):",
      round(speed_sum / valid_speed_count, 2))
print("Zero speed observations:", zero_speed_count)
print("Valid estimated travel-time observations:", valid_time_count)
print("Average estimated segment travel time (minutes):",
      round(travel_time_sum / valid_time_count, 2))

print("\nNOTE: Travel time is estimated from segment length and average speed.")
print("NOTE: Traffic counts are rolling 30-day segment averages, not unique citywide trips.")
print("NOTE: Daily data cannot establish hourly peak-hour vehicle share.")
