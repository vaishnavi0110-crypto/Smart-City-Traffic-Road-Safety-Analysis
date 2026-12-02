from pathlib import Path
import pandas as pd

# -------------------------------------------------
# CONFIGURATION
# -------------------------------------------------
SOURCE = Path("data/processed/aligned/weather_aligned.csv")
OUTPUT = Path("data/processed/aligned/daily_weather_summary.csv")

if not SOURCE.exists():
    raise FileNotFoundError(f"Source file not found: {SOURCE}")

print("=" * 65)
print("DAILY WEATHER SUMMARY GENERATION")
print("=" * 65)

# -------------------------------------------------
# LOAD WEATHER DATA
# -------------------------------------------------
df = pd.read_csv(SOURCE)

print("Source rows:", f"{len(df):,}")
print("Available columns:", list(df.columns))

df["datetime"] = pd.to_datetime(
    df["datetime"],
    errors="coerce"
)

df = df.dropna(subset=["datetime"]).copy()
df["DATE"] = df["datetime"].dt.normalize()

# -------------------------------------------------
# IDENTIFY WEATHER COLUMNS
# -------------------------------------------------
numeric_columns = [
    col for col in df.select_dtypes(include="number").columns
    if col.lower() not in ["date"]
]

print("\nNumeric weather columns:", numeric_columns)

# -------------------------------------------------
# DAILY AGGREGATION
# -------------------------------------------------
aggregation_rules = {}

for col in numeric_columns:
    col_lower = col.lower()

    if "precipitation" in col_lower or "rain" in col_lower:
        aggregation_rules[col] = "sum"

    elif "weather_code" in col_lower:
        aggregation_rules[col] = lambda x: x.mode().iloc[0] if not x.mode().empty else pd.NA

    else:
        aggregation_rules[col] = "mean"

daily = (
    df.groupby("DATE")
    .agg(aggregation_rules)
    .reset_index()
    .sort_values("DATE")
)

daily["DATE"] = daily["DATE"].dt.strftime("%Y-%m-%d")

# -------------------------------------------------
# SAVE OUTPUT
# -------------------------------------------------
OUTPUT.parent.mkdir(parents=True, exist_ok=True)
daily.to_csv(OUTPUT, index=False)

# -------------------------------------------------
# SUMMARY
# -------------------------------------------------
print("\n" + "=" * 65)
print("DAILY WEATHER SUMMARY COMPLETED")
print("=" * 65)

print("Hourly records processed:", f"{len(df):,}")
print("Number of days:", f"{len(daily):,}")
print("First date:", daily["DATE"].min())
print("Last date:", daily["DATE"].max())

print("\nOutput columns:")
print(list(daily.columns))

print("\nPreview:")
print(daily.head(5).to_string(index=False))

print("\nOutput file:", OUTPUT)
print("=" * 65)
