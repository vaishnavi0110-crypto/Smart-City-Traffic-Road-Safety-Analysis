
import pandas as pd
import requests
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "raw"
REPORT_DIR = BASE_DIR / "reports"

REPORT_DIR.mkdir(parents=True, exist_ok=True)

CRASH_FILE = DATA_DIR / "traffic_crashes.csv"

print("=" * 65)
print(" SMART CITY TRAFFIC ANALYTICS - DATA INSPECTION")
print("=" * 65)

# 1. Check accident dataset
print("\n1. TRAFFIC CRASH DATASET")

if not CRASH_FILE.exists():
    print("ERROR: traffic_crashes.csv not found!")
    print("Please check data/raw folder.")
    raise SystemExit

print("File found:", CRASH_FILE.name)
print("File size (MB):", round(CRASH_FILE.stat().st_size / (1024 * 1024), 2))

# Read only first 5 rows initially
df = pd.read_csv(CRASH_FILE, nrows=5, low_memory=False)

print("\nColumns available:")
for column in df.columns:
    print("-", column)

print("\nFirst 5 records:")
print(df.to_string(index=False))

print("\nData types:")
print(df.dtypes)

# 2. Check Chicago congestion dataset metadata
print("\n" + "=" * 65)
print("2. TRAFFIC CONGESTION DATASET")
print("=" * 65)

url = "https://data.cityofchicago.org/api/views/4g9f-3jbs.json"

try:
    response = requests.get(url, timeout=30)
    response.raise_for_status()

    metadata = response.json()

    print("Dataset name:", metadata.get("name"))
    print("Dataset ID:", metadata.get("id"))

    print("\nAvailable fields:")

    for column in metadata.get("columns", []):
        field_name = column.get("fieldName")
        field_type = column.get("dataTypeName")
        if field_name:
            print(f"- {field_name} ({field_type})")

except requests.RequestException as error:
    print("Could not retrieve congestion metadata:", error)

# 3. Save inspection report
report_file = REPORT_DIR / "dataset_inspection.txt"

with open(report_file, "w", encoding="utf-8") as file:
    file.write("SMART CITY TRAFFIC DATASET INSPECTION\n\n")
    file.write(f"Crash dataset: {CRASH_FILE.name}\n")
    file.write(f"File size MB: {CRASH_FILE.stat().st_size / (1024 * 1024):.2f}\n")
    file.write("\nCrash dataset columns:\n")
    file.write("\n".join(df.columns.tolist()))

print("\nInspection report saved:", report_file)
print("\nTASK 1 INSPECTION COMPLETED")
print("=" * 65)
