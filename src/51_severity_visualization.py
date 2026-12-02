import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

file = Path("data/processed/aligned/severity_by_weekday.csv")
output = Path("reports/severity_by_weekday.png")

df = pd.read_csv(file, index_col=0)

day_order = [
    "Monday", "Tuesday", "Wednesday",
    "Thursday", "Friday", "Saturday", "Sunday"
]

df = df.reindex(day_order)

ax = df.plot(
    kind="bar",
    stacked=True,
    figsize=(12, 7),
    width=0.75
)

ax.set_title("Accident Severity Distribution by Day of Week")
ax.set_xlabel("Day of Week")
ax.set_ylabel("Number of Accidents")
ax.legend(title="Severity Group", bbox_to_anchor=(1.02, 1))
ax.tick_params(axis="x", rotation=30)

plt.tight_layout()

output.parent.mkdir(parents=True, exist_ok=True)
plt.savefig(output, dpi=300, bbox_inches="tight")
plt.show()

print("Chart saved:", output)
print("SEVERITY VISUALIZATION COMPLETED")
