import pandas as pd

files = {
    "ACCIDENTS": "data/processed/accidents_cleaned.csv",
    "TRAFFIC": "data/processed/traffic_cleaned.csv",
    "WEATHER": "data/processed/chicago_weather_cleaned.csv"
}

print("=" * 65)
print("SMART CITY DATA VALIDATION")
print("=" * 65)

for name, path in files.items():
    print(f"\n{'-' * 55}")
    print(name)

    df = pd.read_csv(path, nrows=5)
    print("Columns:", df.columns.tolist())

    if name == "ACCIDENTS":
        date_col = "CRASH_DATE"
    elif name == "TRAFFIC":
        date_col = "timestamp"
    else:
        date_col = "datetime"

    dates = pd.read_csv(path, usecols=[date_col], parse_dates=[date_col])
    print("Total records:", len(dates))
    print("Start date:", dates[date_col].min())
    print("End date:", dates[date_col].max())

    missing = pd.read_csv(path).isnull().sum()
    print("Missing values:")
    print(missing[missing > 0].to_string())

print("\nVALIDATION COMPLETED")
