from pathlib import Path
import pandas as pd

# -------------------------------------------------
# CONFIGURATION
# -------------------------------------------------
SOURCE = Path("data/processed/aligned/traffic_aligned.csv")
OUTPUT = Path("data/processed/aligned/daily_traffic_summary.csv")

CHUNK_SIZE = 100000

if not SOURCE.exists():
    raise FileNotFoundError(f"Source file not found: {SOURCE}")

print("=" * 65)
print("DAILY TRAFFIC SUMMARY GENERATION")
print("=" * 65)

# -------------------------------------------------
# PROCESS DATA IN CHUNKS
# -------------------------------------------------
daily_parts = []
road_parts = []
total_rows = 0

for chunk_number, chunk in enumerate(
    pd.read_csv(SOURCE, chunksize=CHUNK_SIZE),
    start=1
):
    total_rows += len(chunk)

    chunk["date"] = pd.to_datetime(
        chunk["date"],
        errors="coerce"
    )

    chunk["vehiclecount"] = pd.to_numeric(
        chunk["vehiclecount"],
        errors="coerce"
    )

    chunk = chunk.dropna(
        subset=["date", "vehiclecount"]
    ).copy()

    chunk["DATE"] = chunk["date"].dt.normalize()

    # Daily segment-level statistics
    daily = (
        chunk.groupby("DATE")
        .agg(
            SEGMENT_OBSERVATIONS=("segmentid", "count"),
            AVG_SEGMENT_VEHICLECOUNT=("vehiclecount", "mean"),
            MAX_SEGMENT_VEHICLECOUNT=("vehiclecount", "max"),
            MIN_SEGMENT_VEHICLECOUNT=("vehiclecount", "min")
        )
        .reset_index()
    )

    daily_parts.append(daily)

    # Keep unique date-road combinations
    roads = (
        chunk[["DATE", "roadname"]]
        .dropna()
        .drop_duplicates()
    )

    road_parts.append(roads)

    print(
        f"Chunk {chunk_number}: "
        f"{total_rows:,} records processed"
    )

# -------------------------------------------------
# COMBINE DAILY STATISTICS
# -------------------------------------------------
if not daily_parts:
    raise ValueError("No valid traffic records found.")

combined = pd.concat(
    daily_parts,
    ignore_index=True
)

final_daily = (
    combined.groupby("DATE")
    .agg(
        SEGMENT_OBSERVATIONS=("SEGMENT_OBSERVATIONS", "sum"),
        TOTAL_VEHICLECOUNT_SUM=("AVG_SEGMENT_VEHICLECOUNT", "sum"),
        MAX_SEGMENT_VEHICLECOUNT=("MAX_SEGMENT_VEHICLECOUNT", "max"),
        MIN_SEGMENT_VEHICLECOUNT=("MIN_SEGMENT_VEHICLECOUNT", "min")
    )
    .reset_index()
)

# Weighted average across segment observations
weighted_avg = (
    combined.assign(
        WEIGHTED_TOTAL=(
            combined["AVG_SEGMENT_VEHICLECOUNT"]
            * combined["SEGMENT_OBSERVATIONS"]
        )
    )
    .groupby("DATE")
    .agg(WEIGHTED_TOTAL=("WEIGHTED_TOTAL", "sum"))
    .reset_index()
)

final_daily = final_daily.merge(
    weighted_avg,
    on="DATE"
)

final_daily["AVG_SEGMENT_VEHICLECOUNT"] = (
    final_daily["WEIGHTED_TOTAL"]
    / final_daily["SEGMENT_OBSERVATIONS"]
)

final_daily = final_daily.drop(
    columns=["TOTAL_VEHICLECOUNT_SUM", "WEIGHTED_TOTAL"]
)

# -------------------------------------------------
# UNIQUE ROAD COUNT
# -------------------------------------------------
all_roads = pd.concat(
    road_parts,
    ignore_index=True
).drop_duplicates()

road_counts = (
    all_roads.groupby("DATE")["roadname"]
    .nunique()
    .reset_index(name="UNIQUE_ROADS")
)

final_daily = final_daily.merge(
    road_counts,
    on="DATE",
    how="left"
)

final_daily = final_daily.sort_values("DATE")

final_daily["DATE"] = (
    final_daily["DATE"].dt.strftime("%Y-%m-%d")
)

# -------------------------------------------------
# SAVE
# -------------------------------------------------
OUTPUT.parent.mkdir(parents=True, exist_ok=True)
final_daily.to_csv(OUTPUT, index=False)

# -------------------------------------------------
# SUMMARY
# -------------------------------------------------
print("\n" + "=" * 65)
print("DAILY TRAFFIC SUMMARY COMPLETED")
print("=" * 65)

print("Source records processed:", f"{total_rows:,}")
print("Number of days:", f"{len(final_daily):,}")
print("First date:", final_daily["DATE"].min())
print("Last date:", final_daily["DATE"].max())

print("\nPreview:")
print(final_daily.head(5).to_string(index=False))

print("\nOutput file:", OUTPUT)
print("=" * 65)
