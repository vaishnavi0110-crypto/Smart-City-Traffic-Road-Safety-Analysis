import pandas as pd

path = "data/processed/dashboard_accidents_data.csv"
df = pd.read_csv(path, low_memory=False)

print("TOTAL ROWS:", len(df))
print("TOTAL COLUMNS:", len(df.columns))
print("\nCOLUMNS:")
print(df.columns.tolist())

print("\nSAMPLE:")
print(df.head(3).to_string(index=False))
