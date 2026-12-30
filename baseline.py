import pandas as pd

# 1. Load the clean data and turn time back into real dates
data = pd.read_csv("data/processed/dataset.csv")
data["time"] = pd.to_datetime(data["time"], utc=True).dt.tz_convert("Europe/Berlin")

# 2. The lazy guess: same hour, one week ago
data["baseline"] = data["consumption_mwh"].shift(168)

# 3. Keep only 2026, our test year
test = data[data["time"].dt.year == 2026]

# 4. Measure how wrong the guess is
error = (test["consumption_mwh"] - test["baseline"]).abs()
mae = error.mean()
percent = mae / test["consumption_mwh"].mean() * 100

print("Test hours:", len(test))
print("Baseline MAE:", round(mae), "MWh")
print("That is", round(percent, 1), "% of average demand")