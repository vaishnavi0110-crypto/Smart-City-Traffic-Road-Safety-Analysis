import glob
import os
import pandas as pd

print("========== RAW CONGESTION FILES ==========")

files = glob.glob("data/raw/*.csv")

for path in files:
    name = os.path.basename(path)

    if "congestion" in name.lower() or "tracker" in name.lower():
        print("\nFILE:", name)
        try:
            df = pd.read_csv(path, nrows=3)
            print("COLUMNS:", df.columns.tolist())
            print(df.head(2).to_string(index=False))
        except Exception as e:
            print("ERROR:", e)

print("\n========== CLUSTER / PREDICTION OUTPUT FILES ==========")

for path in glob.glob("data/processed/**/*", recursive=True):
    if os.path.isfile(path):
        name = os.path.basename(path).lower()
        if any(x in name for x in ["cluster", "kmeans", "prediction", "model", "severity"]):
            print(path)
            try:
                df = pd.read_csv(path, nrows=2)
                print("  COLUMNS:", df.columns.tolist())
            except Exception:
                pass
