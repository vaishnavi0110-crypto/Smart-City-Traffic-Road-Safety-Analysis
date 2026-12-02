import pandas as pd

raw_path = "data/raw/Average_Daily_Traffic_Counts_20261201.csv"
clean_path = "data/processed/traffic_cleaned.csv"

raw = pd.read_csv(raw_path, low_memory=False)
clean = pd.read_csv(clean_path, low_memory=False)

print("RAW ROWS:", len(raw))
print("CLEANED ROWS:", len(clean))

print("\nRAW COLUMNS:")
print(raw.columns.tolist())

print("\nCLEANED COLUMNS:")
print(clean.columns.tolist())

print("\nCLEANED VEHICLE COUNT SUMMARY:")
print(clean["vehiclecount"].describe())

print("\nDATE RANGE:")
print(clean["timestamp"].min(), "to", clean["timestamp"].max())

print("\nSEGMENTS:", clean["segmentid"].nunique())
