import pandas as pd
from pathlib import Path

folder = Path("data/processed/aligned")

print("=" * 70)
print("COMBINED DAILY ANALYSIS DATASET")
print("=" * 70)

files = {
    "ACCIDENTS": "daily_accident_summary.csv",
    "WEATHER": "daily_weather_summary.csv",
    "TRAFFIC": "daily_traffic_summary.csv",
    "CONGESTION": "daily_congestion_summary.csv",
}

datasets = {}

for name, filename in files.items():
    df = pd.read_csv(folder / filename)

    rename_columns = {
        col: f"{name}_{col}"
        for col in df.columns
        if col != "DATE"
    }

    df = df.rename(columns=rename_columns)
    datasets[name] = df

combined = datasets["ACCIDENTS"]

for name in ["WEATHER", "TRAFFIC", "CONGESTION"]:
    combined = combined.merge(
        datasets[name],
        on="DATE",
        how="outer",
        validate="one_to_one"
    )

combined["DATE"] = pd.to_datetime(combined["DATE"])
combined = combined.sort_values("DATE").reset_index(drop=True)

output_file = folder / "combined_daily_analysis.csv"
combined.to_csv(output_file, index=False, date_format="%Y-%m-%d")

print("\nCombined records:", len(combined))
print("Total columns:", len(combined.columns))
print("Date range:", combined["DATE"].min().date(),
      "to", combined["DATE"].max().date())

print("\nMissing dates by dataset:")
for name, df in datasets.items():
    columns = [col for col in df.columns if col != "DATE"]
    missing_rows = combined[columns].isna().all(axis=1).sum()
    print(f"{name}: {missing_rows}")

print("\nMissing values per dataset:")
for name, df in datasets.items():
    columns = [col for col in df.columns if col != "DATE"]
    missing_values = combined[columns].isna().sum().sum()
    print(f"{name}: {missing_values}")

print("\nFirst 5 rows:")
print(combined.head().to_string(index=False))

print("\nSaved:", output_file)
print("\nCOMBINED DATASET CREATED SUCCESSFULLY")
print("=" * 70)
