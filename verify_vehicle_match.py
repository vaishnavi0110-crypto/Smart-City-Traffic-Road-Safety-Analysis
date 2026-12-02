import pandas as pd

raw = pd.read_csv(
    "data/raw/Average_Daily_Traffic_Counts_20261201.csv",
    usecols=["recordid", "vehiclecount"]
)

clean = pd.read_csv(
    "data/processed/traffic_cleaned.csv",
    usecols=["recordid", "vehiclecount"]
)

raw["vehiclecount"] = pd.to_numeric(
    raw["vehiclecount"].astype(str).str.replace(",", "", regex=False),
    errors="coerce"
)

clean["vehiclecount"] = pd.to_numeric(
    clean["vehiclecount"], errors="coerce"
)

raw = raw.sort_values("recordid").reset_index(drop=True)
clean = clean.sort_values("recordid").reset_index(drop=True)

print("RECORD IDs MATCH:", raw["recordid"].equals(clean["recordid"]))
print(
    "VEHICLE COUNTS MATCH:",
    raw["vehiclecount"].equals(clean["vehiclecount"])
)
print("RAW RECORDS:", len(raw))
print("CLEANED RECORDS:", len(clean))
