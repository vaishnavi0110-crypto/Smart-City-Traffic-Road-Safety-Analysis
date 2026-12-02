import pandas as pd
from pathlib import Path

file = Path("data/processed/aligned/accidents_aligned.csv")
output = Path("data/processed/aligned/severity_by_weekday.csv")

df = pd.read_csv(file)

df["CRASH_DATE"] = pd.to_datetime(
    df["CRASH_DATE"], errors="coerce"
)

df = df.dropna(subset=["CRASH_DATE", "SEVERITY_GROUP"])

df["DAY_NAME"] = df["CRASH_DATE"].dt.day_name()

day_order = [
    "Monday", "Tuesday", "Wednesday",
    "Thursday", "Friday", "Saturday", "Sunday"
]

# Count accidents by weekday and severity
summary = (
    df.groupby(["DAY_NAME", "SEVERITY_GROUP"])
    .size()
    .unstack(fill_value=0)
    .reindex(day_order)
)

# Calculate severity percentage within each day
percentage = summary.div(
    summary.sum(axis=1), axis=0
) * 100

summary.to_csv(output)

print("=" * 70)
print("ACCIDENT SEVERITY BY DAY OF WEEK")
print("=" * 70)

print("\nAccident counts:")
print(summary.to_string())

print("\nSeverity distribution (% within each day):")
print(percentage.round(2).to_string())

print("\nTotal records analysed:", len(df))
print("\nSaved:", output)
print("\nSEVERITY ANALYSIS COMPLETED")
print("=" * 70)
