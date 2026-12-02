
import csv
from pathlib import Path

DATA_FOLDER = Path("data/raw")

print("=" * 70)
print("SMART CITY TRAFFIC ANALYTICS - DATASET INSPECTION")
print("=" * 70)

for file in DATA_FOLDER.glob("*.csv"):
    print(f"\nFILE: {file.name}")
    print(f"SIZE: {file.stat().st_size / (1024 * 1024):.2f} MB")

    try:
        with open(file, "r", encoding="utf-8-sig", newline="") as f:
            reader = csv.reader(f)
            headers = next(reader, [])
            sample = next(reader, [])

        print("COLUMNS:", len(headers))
        print("COLUMN NAMES:", headers)
        print("SAMPLE ROW:", sample[:8])

    except Exception as error:
        print("ERROR:", error)

print("\nINSPECTION COMPLETED")
