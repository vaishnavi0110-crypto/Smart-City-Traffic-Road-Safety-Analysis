
import requests
import pandas as pd
from pathlib import Path
from datetime import date, datetime
import calendar
import time

# -----------------------------------------
# 1. PROJECT PATHS
# -----------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

RAW_DIR = BASE_DIR / "data" / "raw"
MONTHLY_DIR = RAW_DIR / "congestion_monthly"

RAW_DIR.mkdir(parents=True, exist_ok=True)
MONTHLY_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = RAW_DIR / "traffic_congestion_daily.csv"

API_URL = "https://data.cityofchicago.org/resource/4g9f-3jbs.json"

START_DATE = date(2024, 6, 11)
END_DATE = date(2026, 5, 1)  # Exclusive

PAGE_SIZE = 50000

# -----------------------------------------
# 2. DOWNLOAD FUNCTION
# -----------------------------------------

def download_month(month_start, month_end, output_file):

    all_pages = []
    offset = 0

    while True:

        params = {
            "$select": (
                "date_trunc_ymd(time) as date,"
                "segment_id,"
                "street,"
                "direction,"
                "from_street,"
                "to_street,"
                "avg(length) as segment_length_miles,"
                "avg(speed) as avg_speed_mph,"
                "avg(bus_count) as avg_bus_count,"
                "avg(message_count) as avg_message_count,"
                "count(*) as observation_count"
            ),

            "$where": (
                f"time >= '{month_start}T00:00:00' "
                f"AND time < '{month_end}T00:00:00' "
                "AND speed >= 0"
            ),

            "$group": (
                "date_trunc_ymd(time),"
                "segment_id,street,direction,"
                "from_street,to_street"
            ),

            "$order": "date,segment_id",
            "$limit": PAGE_SIZE,
            "$offset": offset
        }

        print(f"  Fetching records from offset {offset}...")

        response = requests.get(
            API_URL,
            params=params,
            timeout=180
        )

        response.raise_for_status()

        records = response.json()

        if not records:
            break

        page = pd.DataFrame(records)
        all_pages.append(page)

        print("  Records received:", len(page))

        if len(records) < PAGE_SIZE:
            break

        offset += PAGE_SIZE
        time.sleep(1)

    if all_pages:
        month_df = pd.concat(all_pages, ignore_index=True)
    else:
        month_df = pd.DataFrame()

    month_df.to_csv(output_file, index=False)

    return len(month_df)


# -----------------------------------------
# 3. DOWNLOAD COMPLETE PERIOD
# -----------------------------------------

print("=" * 60)
print("CHICAGO TRAFFIC CONGESTION DATA DOWNLOAD")
print("=" * 60)

current_month = date(START_DATE.year, START_DATE.month, 1)

try:

    while current_month < END_DATE:

        year = current_month.year
        month = current_month.month

        last_day = calendar.monthrange(year, month)[1]

        next_month = (
            date(year + 1, 1, 1)
            if month == 12
            else date(year, month + 1, 1)
        )

        month_start = max(
            START_DATE,
            current_month
        )

        month_end = min(
            END_DATE,
            next_month
        )

        month_file = MONTHLY_DIR / (
            f"congestion_{year}_{month:02d}.csv"
        )

        print(f"\nProcessing: {year}-{month:02d}")

        # Skip already completed months
        if month_file.exists():
            print("Already downloaded. Skipping.")
        else:
            count = download_month(
                month_start,
                month_end,
                month_file
            )

            print("Monthly records saved:", count)

        current_month = next_month

    # -------------------------------------
    # 4. COMBINE MONTHLY DATA
    # -------------------------------------

    print("\nCombining monthly datasets...")

    monthly_files = sorted(
        MONTHLY_DIR.glob("congestion_*.csv")
    )

    if not monthly_files:
        raise ValueError("No monthly data files found.")

    frames = []

    for file in monthly_files:
        temp_df = pd.read_csv(file)

        if not temp_df.empty:
            frames.append(temp_df)

    if not frames:
        raise ValueError("No congestion records downloaded.")

    final_df = pd.concat(
        frames,
        ignore_index=True
    )

    final_df["date"] = pd.to_datetime(
        final_df["date"],
        errors="coerce"
    )

    final_df = final_df.dropna(
        subset=["date", "segment_id", "avg_speed_mph"]
    )

    final_df = final_df.sort_values(
        ["date", "segment_id"]
    )

    final_df = final_df.drop_duplicates(
        subset=["date", "segment_id"]
    )

    final_df.to_csv(
        OUTPUT_FILE,
        index=False
    )

    # -------------------------------------
    # 5. DOWNLOAD SUMMARY
    # -------------------------------------

    print("\n" + "=" * 60)
    print("DOWNLOAD COMPLETED")
    print("=" * 60)

    print("Total records:", len(final_df))
    print("Total columns:", len(final_df.columns))
    print("Unique road segments:",
          final_df["segment_id"].nunique())

    print("Start date:", final_df["date"].min())
    print("End date:", final_df["date"].max())

    print("Output file:", OUTPUT_FILE)

    print("\nFirst 5 records:")
    print(final_df.head().to_string(index=False))

except requests.RequestException as error:
    print("\nAPI DOWNLOAD ERROR:", error)
    print("Completed monthly files are preserved.")
    print("Run this script again to resume.")

except Exception as error:
    print("\nERROR:", error)
