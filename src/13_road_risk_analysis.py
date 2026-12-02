import pandas as pd

file_path = "data/processed/accidents_cleaned.csv"

print("=" * 60)
print("SMART CITY - HIGH RISK ROAD ANALYSIS")
print("=" * 60)

df = pd.read_csv(
    file_path,
    usecols=["STREET_NAME", "CRASH_RECORD_ID", "INJURIES_TOTAL", "INJURIES_FATAL"]
)

df["INJURIES_TOTAL"] = pd.to_numeric(df["INJURIES_TOTAL"], errors="coerce").fillna(0)
df["INJURIES_FATAL"] = pd.to_numeric(df["INJURIES_FATAL"], errors="coerce").fillna(0)

df = df.dropna(subset=["STREET_NAME"])
df["STREET_NAME"] = df["STREET_NAME"].str.strip().str.upper()
df = df[df["STREET_NAME"] != ""]

roads = df.groupby("STREET_NAME").agg(
    crash_count=("CRASH_RECORD_ID", "count"),
    total_injuries=("INJURIES_TOTAL", "sum"),
    total_fatalities=("INJURIES_FATAL", "sum")
).reset_index()

roads = roads.sort_values("crash_count", ascending=False)

threshold = roads["crash_count"].quantile(0.90)
roads["risk_level"] = roads["crash_count"].apply(
    lambda x: "HIGH RISK" if x >= threshold else "NORMAL"
)

roads.to_csv("data/processed/road_risk_analysis.csv", index=False)

print("\nTotal unique streets:", len(roads))
print("High-risk threshold (90th percentile):", round(threshold))
print("\nTOP 15 CRASH-PRONE STREETS:")
print(roads.head(15).to_string(index=False))

print("\nSaved: data/processed/road_risk_analysis.csv")
print("\nROAD RISK ANALYSIS COMPLETED")
