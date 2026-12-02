import pandas as pd
from scipy.stats import pearsonr, spearmanr
from pathlib import Path

file = Path("data/processed/aligned/combined_daily_analysis.csv")
output = Path("data/processed/aligned/correlation_analysis.csv")

df = pd.read_csv(file)

target = "ACCIDENTS_TOTAL_ACCIDENTS"

variables = [
    "WEATHER_temperature_c",
    "WEATHER_humidity_percent",
    "WEATHER_precipitation_mm",
    "WEATHER_wind_speed_mph",
    "TRAFFIC_AVG_SEGMENT_VEHICLECOUNT",
    "CONGESTION_AVG_ESTIMATED_SPEED_MPH",
]

results = []

print("=" * 75)
print("ACCIDENTS AND TRAFFIC / WEATHER CORRELATION ANALYSIS")
print("=" * 75)

for variable in variables:
    pair = df[[target, variable]].dropna()

    pearson_r, pearson_p = pearsonr(
        pair[target], pair[variable]
    )

    spearman_r, spearman_p = spearmanr(
        pair[target], pair[variable]
    )

    results.append({
        "VARIABLE": variable,
        "VALID_DAYS": len(pair),
        "PEARSON_CORRELATION": pearson_r,
        "PEARSON_P_VALUE": pearson_p,
        "SPEARMAN_CORRELATION": spearman_r,
        "SPEARMAN_P_VALUE": spearman_p,
    })

    print(f"\nVariable: {variable}")
    print("Valid days:", len(pair))
    print(f"Pearson correlation: {pearson_r:.4f}")
    print(f"Pearson p-value: {pearson_p:.6f}")
    print(f"Spearman correlation: {spearman_r:.4f}")
    print(f"Spearman p-value: {spearman_p:.6f}")

result_df = pd.DataFrame(results)
result_df.to_csv(output, index=False)

print("\n" + "=" * 75)
print("CORRELATION SUMMARY")
print("=" * 75)
print(result_df.round(4).to_string(index=False))

print("\nSaved:", output)
print("\nCORRELATION ANALYSIS COMPLETED")
print("=" * 75)
