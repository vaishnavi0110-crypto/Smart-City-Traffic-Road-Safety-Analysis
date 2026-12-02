import pandas as pd
from pathlib import Path

files = [
    "data/processed/accidents_cleaned.csv",
    "data/processed/traffic_cleaned.csv",
    "data/processed/chicago_weather_cleaned.csv"
]

for file in files:
    path = Path(file)
    print("\n" + "=" * 60)
    print("FILE:", file)

    if not path.exists():
        print("FILE NOT FOUND")
        continue

    df = pd.read_csv(path, nrows=3)
    print("COLUMNS:", df.columns.tolist())
    print("\nSAMPLE:")
    print(df.to_string(index=False))
