import pandas as pd

file_path = "data/raw/chicago_weather.csv"

# Skip metadata rows and read actual weather records
df = pd.read_csv(file_path, skiprows=2)

# Clean column names
df.columns = [
    "datetime",
    "temperature_c",
    "humidity_percent",
    "precipitation_mm",
    "wind_speed_mph",
    "weather_code"
]

# Convert data types
df["datetime"] = pd.to_datetime(df["datetime"])
for col in df.columns[1:]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

print("=" * 60)
print("CHICAGO WEATHER DATA - CORRECTED")
print("=" * 60)

print("\nShape:", df.shape)
print("\nColumns:", df.columns.tolist())
print("\nFirst 10 Records:")
print(df.head(10).to_string(index=False))

print("\nDate Range:")
print(df["datetime"].min(), "to", df["datetime"].max())

print("\nMissing Values:")
print(df.isnull().sum())

# Save corrected dataset
df.to_csv("data/processed/chicago_weather_cleaned.csv", index=False)

print("\nSUCCESS: Cleaned weather dataset saved!")
