import pandas as pd

files = [
    ("CONGESTION", "data/processed/aligned/congestion_aligned.csv"),
    ("TRAFFIC", "data/processed/traffic_cleaned.csv"),
    ("TRANSPORTATION", "data/raw/transportation_20261201.csv"),
]

for name, path in files:
    print("\n" + "=" * 65)
    print(name, "DATASET")
    print("=" * 65)

    df = pd.read_csv(path, nrows=5)
    print("COLUMNS:")
    for col in df.columns:
        print("-", col)

    print("\nSAMPLE:")
    print(df.head(3).to_string(index=False))
