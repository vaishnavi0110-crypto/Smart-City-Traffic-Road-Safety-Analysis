import pandas as pd

path = "data/processed/traffic_safety_kpis.csv"
df = pd.read_csv(path)

new_rows = [
    {
        "dataset": "Congestion",
        "metric": "Average Estimated Segment Speed MPH",
        "value": 24.98,
        "definition": "Mean of 701761 valid positive estimated segment-speed observations; not individual vehicle speed."
    },
    {
        "dataset": "Congestion",
        "metric": "Average Estimated Segment Travel Time Minutes",
        "value": 1.30,
        "definition": "Estimated as segment length divided by estimated segment speed multiplied by 60; not directly observed travel time."
    },
    {
        "dataset": "Traffic",
        "metric": "Valid Segment Vehicle Count Observations",
        "value": 1203880,
        "definition": "Number of valid daily segment-level vehicle count records."
    },
    {
        "dataset": "Congestion",
        "metric": "Valid Positive Speed Observations",
        "value": 701761,
        "definition": "Number of congestion records with positive estimated segment speed."
    }
]

df = df[~df["metric"].isin([r["metric"] for r in new_rows])]
df = pd.concat([df, pd.DataFrame(new_rows)], ignore_index=True)

df.to_csv(path, index=False)

print("UPDATED KPI FILE:", path)
print("TOTAL KPI METRICS:", len(df))
print(df.tail(4).to_string(index=False))
