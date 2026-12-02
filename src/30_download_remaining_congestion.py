from pathlib import Path
from datetime import date
import time
import requests
import pandas as pd

# -------------------------------------------------
# CONFIGURATION
# -------------------------------------------------
BASE_URL = "https://data.cityofchicago.org/resource/4g9f-3jbs.json"

OUTPUT_DIR = Path("data/raw/congestion_monthly")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

PAGE_SIZE = 10000
TIMEOUT = 180
MAX_RETRIES = 5

SELECT = (
    "date_trunc_ymd(time) as date, "
    "segment_id, street, direction, from_street, to_street, "
    "avg(length) as segment_length_miles, "
    "avg(speed) as avg_speed_mph, "
    "avg(bus_count) as avg_bus_count, "
    "avg(message_count) as avg_message_count, "
    "count(*) as observation_count"
)

GROUP = (
    "date_trunc_ymd(time), segment_id, street, "
    "direction, from_street, to_street"
)

ORDER = (
    "date, segment_id, street, direction, "
    "from_street, to_street"
)

session = requests.Session()
session.headers.update({
    "User-Agent": "SmartCityTrafficSafetyAnalytics/1.0"
})


def download_month(year, month):
    start_date = date(year, month, 1)

    if month == 12:
        end_date = date(year + 1, 1, 1)
    else:
        end_date = date(year, month + 1, 1)

    filename = f"congestion_{year}_{month:02d}.csv"
    output_file = OUTPUT_DIR / filename
    temp_file = OUTPUT_DIR / f"{filename}.part"

    if output_file.exists() and output_file.stat().st_size > 0:
        print(f"\nSKIPPING existing file: {filename}")
        return

    if temp_file.exists():
        temp_file.unlink()

    print("\n" + "=" * 60)
    print(f"DOWNLOADING: {year}-{month:02d}")
    print("=" * 60)

    offset = 0
    total_rows = 0
    page_number = 0

    while True:
        params = {
            "$select": SELECT,
            "$where": (
                f"time >= '{start_date}T00:00:00' "
                f"AND time < '{end_date}T00:00:00' "
                f"AND speed >= 0"
            ),
            "$group": GROUP,
            "$order": ORDER,
            "$limit": PAGE_SIZE,
            "$offset": offset
        }

        for attempt in range(1, MAX_RETRIES + 1):
            try:
                response = session.get(
                    BASE_URL,
                    params=params,
                    timeout=TIMEOUT
                )
                response.raise_for_status()
                records = response.json()
                break

            except Exception as error:
                print(
                    f"Request failed ({attempt}/{MAX_RETRIES}): "
                    f"{error}"
                )

                if attempt == MAX_RETRIES:
                    raise

                time.sleep(attempt * 5)

        if not records:
            break

        page_number += 1

        page_df = pd.DataFrame(records)

        page_df.to_csv(
            temp_file,
            mode="a",
            index=False,
            header=(total_rows == 0)
        )

        rows = len(page_df)
        total_rows += rows
        offset += rows

        print(
            f"Page {page_number}: {rows:,} rows | "
            f"Total: {total_rows:,}"
        )

        if rows < PAGE_SIZE:
            break

        time.sleep(0.5)

    if total_rows == 0:
        print(f"No records returned for {year}-{month:02d}")
        if temp_file.exists():
            temp_file.unlink()
        return

    temp_file.replace(output_file)

    print(f"COMPLETED: {filename}")
    print(f"Total rows: {total_rows:,}")
    print(f"File size: {output_file.stat().st_size:,} bytes")


# -------------------------------------------------
# DOWNLOAD AUGUST 2024 TO APRIL 2026
# -------------------------------------------------
for year, month in [
    (y, m)
    for y in range(2024, 2027)
    for m in range(1, 13)
    if (y, m) >= (2024, 8) and (y, m) <= (2026, 4)
]:
    download_month(year, month)

print("\n" + "=" * 60)
print("CONGESTION DOWNLOAD PROCESS FINISHED")
print("=" * 60)
