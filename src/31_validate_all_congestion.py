from pathlib import Path
import pandas as pd

# -------------------------------------------------
# CONFIGURATION
# -------------------------------------------------
DATA_DIR = Path("data/raw/congestion_monthly")

EXPECTED_START = pd.Timestamp("2024-06-11")
EXPECTED_END = pd.Timestamp("2026-04-30")

duplicate_columns = [
    "date", "segment_id", "street",
    "direction", "from_street", "to_street"
]

print("=" * 75)
print("SMART CITY - CONGESTION DATA VALIDATION")
print("=" * 75)

all_rows = 0
all_files_valid = True
all_dates = set()

for year in range(2024, 2027):
    for month in range(1, 13):

        month_start = pd.Timestamp(year, month, 1)

        if month_start < pd.Timestamp("2024-06-01"):
            continue
        if month_start > pd.Timestamp("2026-04-01"):
            continue

        if year == 2024 and month == 6:
            filename = "congestion_2024_06_pilot.csv"
        else:
            filename = f"congestion_{year}_{month:02d}.csv"

        file_path = DATA_DIR / filename

        print("\n" + "-" * 75)
        print("FILE:", filename)

        if not file_path.exists():
            print("STATUS: MISSING FILE")
            all_files_valid = False
            continue

        try:
            df = pd.read_csv(file_path)

            required_columns = duplicate_columns + [
                "avg_speed_mph",
                "segment_length_miles",
                "avg_bus_count",
                "avg_message_count",
                "observation_count"
            ]

            missing_columns = [
                col for col in required_columns
                if col not in df.columns
            ]

            if missing_columns:
                print("MISSING COLUMNS:", missing_columns)
                all_files_valid = False
                continue

            df["date"] = pd.to_datetime(
                df["date"], errors="coerce"
            )

            invalid_dates = int(df["date"].isna().sum())
            valid_dates = df["date"].dropna()

            duplicate_count = int(
                df.duplicated(subset=duplicate_columns).sum()
            )

            missing_values = int(df.isna().sum().sum())

            if len(valid_dates):
                min_date = valid_dates.min()
                max_date = valid_dates.max()
                unique_dates = sorted(valid_dates.dt.date.unique())
                all_dates.update(unique_dates)
            else:
                min_date = None
                max_date = None
                unique_dates = []

            print("Rows:", f"{len(df):,}")
            print("Columns:", len(df.columns))
            print("Start date:", min_date)
            print("End date:", max_date)
            print("Unique dates:", len(unique_dates))
            print("Invalid dates:", invalid_dates)
            print("Duplicate records:", f"{duplicate_count:,}")
            print("Missing values:", f"{missing_values:,}")

            all_rows += len(df)

            if (
                len(df) == 0
                or invalid_dates > 0
                or duplicate_count > 0
                or missing_values > 0
            ):
                print("STATUS: CHECK REQUIRED")
                all_files_valid = False
            else:
                print("STATUS: BASIC CHECK PASSED")

        except Exception as error:
            print("STATUS: ERROR")
            print("ERROR:", error)
            all_files_valid = False

# -------------------------------------------------
# OVERALL DATE COVERAGE
# -------------------------------------------------
print("\n" + "=" * 75)
print("OVERALL CONGESTION DATA SUMMARY")
print("=" * 75)

print("Total rows:", f"{all_rows:,}")
print("Unique dates:", len(all_dates))

if all_dates:
    print("First available date:", min(all_dates))
    print("Last available date:", max(all_dates))

    expected_dates = set(
        pd.date_range(
            EXPECTED_START,
            EXPECTED_END,
            freq="D"
        ).date
    )

    missing_dates = sorted(expected_dates - all_dates)

    print("Expected calendar days:", len(expected_dates))
    print("Missing calendar dates:", len(missing_dates))

    if missing_dates:
        print("Missing date examples:", missing_dates[:20])
    else:
        print("All expected calendar dates are represented.")

print("\nOverall file validation:",
      "PASSED" if all_files_valid else "CHECK REQUIRED")

print("=" * 75)
print("VALIDATION COMPLETED")
print("=" * 75)
