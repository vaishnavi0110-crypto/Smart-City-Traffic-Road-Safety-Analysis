import pandas as pd

path = "data/processed/road_risk_analysis.csv"
df = pd.read_csv(path)

print("COLUMNS:", df.columns.tolist())
print("\nTOTAL ROAD RECORDS:", len(df))
print("\nSAMPLE RECORDS:")
print(df.head(5).to_string(index=False))

for col in df.columns:
    if any(word in col.lower() for word in ["risk", "threshold", "percentile", "crash", "street"]):
        print(f"\n--- {col} ---")
        print(df[col].value_counts(dropna=False).head(15).to_string())
