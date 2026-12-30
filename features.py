import pandas as pd
import holidays

# 1. Load
data = pd.read_csv("data/processed/dataset.csv")
data["time"] = pd.to_datetime(data["time"], utc=True).dt.tz_convert("Europe/Berlin")

# 2. Clues from the time
data["hour"] = data["time"].dt.hour
data["weekday"] = data["time"].dt.weekday
data["month"] = data["time"].dt.month

# 3. Is it a public holiday in Hamburg? 1 = yes, 0 = no
hamburg = holidays.Germany(subdiv="HH", years=[2023, 2024, 2025, 2026])
data["is_holiday"] = data["time"].dt.date.isin(list(hamburg.keys())).astype(int)

# 4. Demand one week ago, then drop the first week (it has none)
data["last_week"] = data["consumption_mwh"].shift(168)
data = data.dropna()

# 5. Save and check
data.to_csv("data/processed/features.csv", index=False)
print("Rows:", len(data))
print(data.groupby("weekday")["consumption_mwh"].mean().round())
print(data.groupby("is_holiday")["consumption_mwh"].mean().round())