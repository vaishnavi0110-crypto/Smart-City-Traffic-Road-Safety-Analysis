import pandas as pd

path = "data/raw/Average_Daily_Traffic_Counts_20261201.csv"

df = pd.read_csv(path, nrows=5)

print("RAW DATA COLUMNS:")
for col in df.columns:
    print("-", col)

print("\nSAMPLE RECORDS:")
print(df.to_string(index=False))

print("\nTIME-RELATED COLUMNS:")
for col in df.columns:
    if any(x in col.lower() for x in ["hour", "time", "date", "timestamp"]):
        print("FOUND:", col)
