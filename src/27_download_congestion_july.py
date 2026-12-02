import requests
import pandas as pd
from pathlib import Path
import time

API_URL = "https://data.cityofchicago.org/resource/4g9f-3jbs.json"

START_DATE = "2024-07-01T00:00:00"
END_DATE = "2024-08-01T00:00:00"

PAGE_SIZE = 10000
MAX_RETRIES = 3

OUTPUT_DIR = Path("data/raw/congestion_monthly")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = OUTPUT_DIR / "congestion_2024_07.csv"
TEMP_FILE = OUTPUT_DIR / "congestion_2024_07.part.csv"

if OUTPUT_FILE.exists():
    print("July dataset already exists. Not overwriting.")
    raise SystemExit

if TEMP_FILE.exists():
    print("Temporary file already exists.")
    print("Please keep it safe and contact me before running again.")
    raise SystemExit

params_base = {
    "$select": (
        "date_trunc_ymd(time) as date, "
        "segment_id, street, direction, from_street, to_street, "
        "avg(length) as segment_length_miles, "
        "avg(speed) as avg_speed_mph, "
        "avg(bus_count) as avg_bus_count, "
        "avg(message_count) as avg_message_count, "
        "count(*) as observation_count"
    ),
    "$where": (
        f"time >= '{START_DATE}' "
        f"AND time < '{END_DATE}' "
        "AND speed >= 0"
    ),
    "$group": (
        "date_trunc_ymd(time), segment_id, street, "
        "direction, from_street, to_street"
    ),
    "$order": "date, segment_id, street, direction, from_street, to_street"
}

offset = 0
total_rows = 0
page_number = 0

print("SMART CITY - JULY 2024 CONGESTION DOWNLOAD")
print("Period: July 1 to July 31, 2024")
print("Page size:", PAGE_SIZE)
print("-" * 55)

try:
    while True:
        params = params_base.copy()
        params["$limit"] = PAGE_SIZE
        params["$offset"] = offset

        response = None

        for attempt in range(1, MAX_RETRIES + 1):
            try:
                print(f"Downloading page {page_number + 1}...")
                response = requests.get(
                    API_URL, params=params, timeout=180
                )
                response.raise_for_status()
                break
            except requests.exceptions.RequestException as error:
                print(f"Attempt {attempt} failed:", error)
                if attempt == MAX_RETRIES:
                    raise
                time.sleep(5 * attempt)

        records = response.json()

        if not records:
            break

        df = pd.DataFrame(records)
        df.to_csv(
            TEMP_FILE,
            mode="a",
            index=False,
            header=not TEMP_FILE.exists(),
            encoding="utf-8"
        )

        page_number += 1
        total_rows += len(df)
        offset += PAGE_SIZE

        print(
            f"Page {page_number} completed | "
            f"Rows: {len(df):,} | Total: {total_rows:,}"
        )

        if len(records) < PAGE_SIZE:
            break

    if total_rows == 0:
        print("No records returned.")
        raise SystemExit

    TEMP_FILE.replace(OUTPUT_FILE)

    print("-" * 55)
    print("JULY DOWNLOAD COMPLETED")
    print("Total rows:", f"{total_rows:,}")
    print("Total pages:", page_number)
    print("File size (MB):", round(
        OUTPUT_FILE.stat().st_size / (1024 * 1024), 2
    ))
    print("Saved:", OUTPUT_FILE)

except Exception as error:
    print("-" * 55)
    print("DOWNLOAD FAILED:", error)
    print("Temporary file, if created:", TEMP_FILE)
