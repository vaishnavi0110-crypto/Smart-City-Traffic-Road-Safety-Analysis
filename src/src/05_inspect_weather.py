import pandas as pd

file_path = "data/raw/chicago_weather.csv"

df = pd.read_csv(file_path)

print("=" * 60)
print("CHICAGO WEATHER DATASET INSPECTION")
print("=" * 60)

print("\nShape:", df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

print("\nFirst 10 Rows:")
print(df.head(10).to_string())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nData Types:")
print(df.dtypes)

print("\nWeather Inspection Completed")