import os
import pandas as pd

files = [
    "data/processed/traffic_cleaned.csv",
    "data/processed/hourly_traffic_analysis.csv",
    "data/processed/daywise_analysis.csv",
    "data/processed/road_traffic_analysis.csv",
    "data/processed/road_risk_analysis.csv",
    "data/processed/monthly_analysis.csv",
    "data/processed/aligned/congestion_aligned.csv",
    "data/processed/aligned/combined_daily_analysis.csv",
    "data/processed/traffic_safety_kpis.csv"
]

for path in files:
    print("\n" + "=" * 75)
    print("FILE:", path)

    if not os.path.exists(path):
        print("STATUS: NOT FOUND")
        continue

    try:
        df = pd.read_csv(path, nrows=5)
        print("STATUS: FOUND")
        print("COLUMNS:", df.columns.tolist())
        print("SAMPLE:")
        print(df.head(2).to_string(index=False))
    except Exception as e:
        print("ERROR:", str(e))
