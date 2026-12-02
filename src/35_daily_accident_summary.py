from pathlib import Path
import pandas as pd

# -------------------------------------------------
# CONFIGURATION
# -------------------------------------------------
SOURCE = Path("data/processed/aligned/accidents_aligned.csv")
OUTPUT = Path("data/processed/aligned/daily_accident_summary.csv")

CHUNK_SIZE = 100000

INJURY_COLUMNS = [
    "INJURIES_TOTAL",
    "INJURIES_FATAL",
    "INJURIES_INCAPACITATING",
    "INJURIES_NON_INCAPACITATING",
    "INJURIES_REPORTED_NOT_EVIDENT",
    "INJURIES_NO_INDICATION"
]

if not SOURCE.exists():
    raise FileNotFoundError(f"Source file not found: {SOURCE}")

print("=" * 65)
print("DAILY ACCIDENT SUMMARY GENERATION")
print("=" * 65)

partial_summaries = []
available_injury_columns = None
total_rows = 0

# -------------------------------------------------
# READ AND AGGREGATE IN CHUNKS
# -------------------------------------------------
for chunk_number, chunk in enumerate(
    pd.read_csv(SOURCE, chunksize=CHUNK_SIZE),
    start=1
):
    total_rows += len(chunk)

    if available_injury_columns is None:
        available_injury_columns = [
            col for col in INJURY_COLUMNS
            if col in chunk.columns
        ]

        print("Available injury columns:", available_injury_columns)

    chunk["CRASH_DATE"] = pd.to_datetime(
        chunk["CRASH_DATE"],
        errors="coerce"
    )

    chunk = chunk.dropna(subset=["CRASH_DATE"]).copy()
    chunk["DATE"] = chunk["CRASH_DATE"].dt.normalize()

    for col in available_injury_columns:
        chunk[col] = pd.to_numeric(
            chunk[col],
            errors="coerce"
        ).fillna(0)

    aggregations = {
        "TOTAL_ACCIDENTS": ("DATE", "size")
    }

    for col in available_injury_columns:
        aggregations[col] = (col, "sum")

    daily = (
        chunk.groupby("DATE")
        .agg(**aggregations)
        .reset_index()
    )

    partial_summaries.append(daily)

    print(
        f"Chunk {chunk_number}: "
        f"{total_rows:,} records processed"
    )

# -------------------------------------------------
# COMBINE PARTIAL SUMMARIES
# -------------------------------------------------
if not partial_summaries:
    raise ValueError("No valid accident records found.")

combined = pd.concat(
    partial_summaries,
    ignore_index=True
)

final_summary = (
    combined.groupby("DATE")
    .sum(numeric_only=True)
    .reset_index()
    .sort_values("DATE")
)

final_summary["DATE"] = final_summary["DATE"].dt.strftime("%Y-%m-%d")

OUTPUT.parent.mkdir(parents=True, exist_ok=True)
final_summary.to_csv(OUTPUT, index=False)

# -------------------------------------------------
# SUMMARY
# -------------------------------------------------
print("\n" + "=" * 65)
print("DAILY ACCIDENT SUMMARY COMPLETED")
print("=" * 65)

print("Source records processed:", f"{total_rows:,}")
print("Number of days:", f"{len(final_summary):,}")
print("First date:", final_summary["DATE"].min())
print("Last date:", final_summary["DATE"].max())
print("Total accidents:", f"{final_summary['TOTAL_ACCIDENTS'].sum():,}")

if "INJURIES_TOTAL" in final_summary.columns:
    print("Total injuries:", f"{final_summary['INJURIES_TOTAL'].sum():,.0f}")

if "INJURIES_FATAL" in final_summary.columns:
    print("Fatal injuries:", f"{final_summary['INJURIES_FATAL'].sum():,.0f}")

print("\nOutput file:", OUTPUT)
print("\nPreview:")
print(final_summary.head(5).to_string(index=False))

print("=" * 65)
