import requests
import pandas as pd
from pathlib import Path
import time

# -------------------------------------------------
# 1. CONFIGURATION - JUNE 2024 PILOT ONLY
# -------------------------------------------------

API_URL = "https://data.cityofchicago.org/resource/4g9f-3jbs.json"

START_DATE = "2024-06-11T00:00:00"
END_DATE = "2024-07-01T00:00:00"

PAGE_SIZE = 10000
MAX_RETRIES = 3

OUTPUT_DIR = Path("data/raw/congestion_monthly")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = OUTPUT_DIR / "congestion_2024_06_pilot.csv"
TEMP_FILE = OUTPUT_DIR / "congestion_2024_06_pilot.part.csv"

# -------------------------------------------------
# 2. API QUERY
# -------------------------------------------------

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
    "$order": "date, segment_id"
}

# -------------------------------------------------
# 3. SAFETY CHECK
# -------------------------------------------------

if OUTPUT_FILE.exists():
    print("PILOT FILE ALREADY EXISTS:")
    print(OUTPUT_FILE)
    print("Existing file will NOT be overwritten.")
    raise SystemExit

print("SMART CITY - CONGESTION PILOT DOWNLOAD")
print("Period: June 11, 2024 to June 30, 2024")
print("Page size:", PAGE_SIZE)
print("Output:", OUTPUT_FILE)
print("-" * 55)

# -------------------------------------------------
# 4. PAGINATED DOWNLOAD
# -------------------------------------------------

offset = 0
total_rows = 0
page_number = 0

try:
    while True:
        params = params_base.copy()
        params["$limit"] = PAGE_SIZE
        params["$offset"] = offset

        response = None

        for attempt in range(1, MAX_RETRIES + 1):
            try:
                print(
                    f"Downloading page {page_number + 1} "
                    f"(offset={offset})..."
                )

                response = requests.get(
                    API_URL,
                    params=params,
                    timeout=180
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
            print("No more records returned.")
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
            f"Rows: {len(df):,} | "
            f"Total: {total_rows:,}"
        )

        if len(records) < PAGE_SIZE:
            break

    # -------------------------------------------------
    # 5. FINALIZE
    # -------------------------------------------------

    if total_rows == 0:
        print("No data downloaded. Check the API response.")
        raise SystemExit

    TEMP_FILE.replace(OUTPUT_FILE)

    print("-" * 55)
    print("PILOT DOWNLOAD COMPLETED SUCCESSFULLY")
    print("Total rows:", f"{total_rows:,}")
    print("Total pages:", page_number)
    print("Saved file:", OUTPUT_FILE)
    print("File size (MB):", round(OUTPUT_FILE.stat().st_size / (1024 * 1024), 2))

except Exception as error:
    print("-" * 55)
    print("DOWNLOAD NOT COMPLETED")
    print("Error:", error)
    print("Temporary file, if created:", TEMP_FILE)
    print("You can share this error for troubleshooting.")
