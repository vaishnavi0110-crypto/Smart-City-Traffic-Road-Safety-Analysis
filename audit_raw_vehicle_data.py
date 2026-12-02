import pandas as pd

path = "data/raw/Average_Daily_Traffic_Counts_20261201.csv"

df = pd.read_csv(path, low_memory=False)

df["vehiclecount"] = (
    df["vehiclecount"].astype(str)
    .str.replace(",", "", regex=False)
)
df["vehiclecount"] = pd.to_numeric(df["vehiclecount"], errors="coerce")
df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce")

print("========== RAW VEHICLE DATA AUDIT ==========")
print("Total rows:", len(df))
print("Total columns:", len(df.columns))
print("Date range:", df["timestamp"].min(), "to", df["timestamp"].max())
print("Unique road segments:", df["segmentid"].nunique())
print("Unique roads:", df["roadname"].nunique())
print("Unique dates:", df["timestamp"].nunique())
print("Missing vehicle counts:", df["vehiclecount"].isna().sum())
print("Zero vehicle counts:", (df["vehiclecount"] == 0).sum())
print("Negative vehicle counts:", (df["vehiclecount"] < 0).sum())
print("Duplicate record IDs:", df["recordid"].duplicated().sum())

print("\nVEHICLE COUNT STATISTICS:")
print(df["vehiclecount"].describe())

print("\nTOP 10 ROADS BY AVERAGE VEHICLE COUNT:")
print(
    df.groupby("roadname")["vehiclecount"]
    .mean()
    .sort_values(ascending=False)
    .head(10)
)

print("\nDAILY RECORD COUNTS:")
print(df.groupby(df["timestamp"].dt.to_period("M")).size().tail(12))
