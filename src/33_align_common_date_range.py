from pathlib import Path
import pandas as pd

# -------------------------------------------------
# CONFIGURATION
# -------------------------------------------------
START_DATE = pd.Timestamp("2024-06-11")
END_DATE = pd.Timestamp("2026-05-01")  # exclusive

OUTPUT_DIR = Path("data/processed/aligned")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

DATASETS = {
    "accidents": (
        Path("data/processed/accidents_cleaned.csv"),
        "CRASH_DATE",
        100000
    ),
    "traffic": (
        Path("data/processed/traffic_cleaned.csv"),
        "date",
        100000
    ),
    "weather": (
        Path("data/processed/chicago_weather_cleaned.csv"),
        "datetime",
        10000
    )
}

# -------------------------------------------------
# FILTER DATASETS IN CHUNKS
# -------------------------------------------------
def filter_dataset(name, source, date_column, chunk_size):
    output = OUTPUT_DIR / f"{name}_aligned.csv"

    if not source.exists():
        raise FileNotFoundError(f"Source file not found: {source}")

    if output.exists():
        output.unlink()

    total_rows = 0
    kept_rows = 0
    first_chunk = True

    print("\n" + "=" * 60)
    print("PROCESSING:", name.upper())
    print("=" * 60)

    for chunk in pd.read_csv(source, chunksize=chunk_size):
        total_rows += len(chunk)

        dates = pd.to_datetime(
            chunk[date_column],
            errors="coerce"
        )

        mask = (
            dates.ge(START_DATE)
            & dates.lt(END_DATE)
        )

        filtered = chunk.loc[mask].copy()

        if not filtered.empty:
            filtered.to_csv(
                output,
                mode="w" if first_chunk else "a",
                header=first_chunk,
                index=False
            )

            kept_rows += len(filtered)
            first_chunk = False

        print(
            f"Read: {total_rows:,} | "
            f"Kept: {kept_rows:,}"
        )

    print("Output:", output)
    print("Original rows:", f"{total_rows:,}")
    print("Aligned rows:", f"{kept_rows:,}")

    return kept_rows


# -------------------------------------------------
# PROCESS ACCIDENTS, TRAFFIC AND WEATHER
# -------------------------------------------------
summary = {}

for name, (source, date_column, chunk_size) in DATASETS.items():
    summary[name] = filter_dataset(
        name,
        source,
        date_column,
        chunk_size
    )

# -------------------------------------------------
# COMBINE MONTHLY CONGESTION FILES
# -------------------------------------------------
print("\n" + "=" * 60)
print("COMBINING CONGESTION FILES")
print("=" * 60)

congestion_dir = Path("data/raw/congestion_monthly")
congestion_output = OUTPUT_DIR / "congestion_aligned.csv"

congestion_files = sorted(
    congestion_dir.glob("congestion_*.csv")
)

if len(congestion_files) != 23:
    raise ValueError(
        f"Expected 23 congestion files, found {len(congestion_files)}"
    )

if congestion_output.exists():
    congestion_output.unlink()

congestion_rows = 0
first_chunk = True

for file in congestion_files:
    print("Reading:", file.name)

    for chunk in pd.read_csv(file, chunksize=10000):
        dates = pd.to_datetime(
            chunk["date"],
            errors="coerce"
        )

        mask = (
            dates.ge(START_DATE)
            & dates.lt(END_DATE)
        )

        filtered = chunk.loc[mask]

        if not filtered.empty:
            filtered.to_csv(
                congestion_output,
                mode="w" if first_chunk else "a",
                header=first_chunk,
                index=False
            )

            congestion_rows += len(filtered)
            first_chunk = False

summary["congestion"] = congestion_rows

# -------------------------------------------------
# FINAL SUMMARY
# -------------------------------------------------
print("\n" + "=" * 60)
print("COMMON DATE RANGE ALIGNMENT SUMMARY")
print("=" * 60)

print("Start date:", START_DATE.date())
print("End date:", (END_DATE - pd.Timedelta(days=1)).date())

for name, rows in summary.items():
    print(f"{name.upper():15}: {rows:,} rows")

print("\nOutput folder:", OUTPUT_DIR)
print("ALIGNMENT PROCESS COMPLETED")
print("=" * 60)
