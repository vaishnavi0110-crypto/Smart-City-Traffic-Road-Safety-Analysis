import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

file = Path("data/processed/aligned/combined_daily_analysis.csv")
output = Path("reports/correlation_heatmap.png")

df = pd.read_csv(file)

columns = [
    "ACCIDENTS_TOTAL_ACCIDENTS",
    "WEATHER_temperature_c",
    "WEATHER_humidity_percent",
    "WEATHER_precipitation_mm",
    "WEATHER_wind_speed_mph",
    "TRAFFIC_AVG_SEGMENT_VEHICLECOUNT",
    "CONGESTION_AVG_ESTIMATED_SPEED_MPH",
]

labels = [
    "Accidents",
    "Temperature",
    "Humidity",
    "Precipitation",
    "Wind Speed",
    "Traffic Indicator",
    "Estimated Speed",
]

corr = df[columns].corr(method="pearson")
corr.index = labels
corr.columns = labels

fig, ax = plt.subplots(figsize=(11, 8))

image = ax.imshow(corr, cmap="RdYlGn", vmin=-1, vmax=1)

ax.set_xticks(range(len(labels)))
ax.set_yticks(range(len(labels)))
ax.set_xticklabels(labels, rotation=35, ha="right")
ax.set_yticklabels(labels)

for i in range(len(labels)):
    for j in range(len(labels)):
        ax.text(
            j, i,
            f"{corr.iloc[i, j]:.2f}",
            ha="center",
            va="center"
        )

plt.colorbar(image, ax=ax, label="Pearson Correlation")
ax.set_title("Smart City - Traffic and Weather Correlation")
plt.tight_layout()

output.parent.mkdir(parents=True, exist_ok=True)
plt.savefig(output, dpi=300, bbox_inches="tight")
plt.show()

print("Heatmap saved:", output)
