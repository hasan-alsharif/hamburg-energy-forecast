import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.metrics import mean_absolute_error

# 1. Load
data = pd.read_csv("data/processed/features.csv")
data["time"] = pd.to_datetime(data["time"], utc=True).dt.tz_convert("Europe/Berlin")

# 2. The clues (X) and the answer (y)
clues = ["hour", "weekday", "month", "is_holiday", "temperature_c", "last_week"]
answer = "consumption_mwh"

# 3. Learn from 2023-2025, test on 2026
train = data[data["time"].dt.year < 2026]
test = data[data["time"].dt.year == 2026]

# 4. The score to beat
print("Baseline MAE:", round(mean_absolute_error(test[answer], test["last_week"])))

# 5. Train and score both models
linear = LinearRegression()
linear.fit(train[clues], train[answer])
print("Linear MAE:", round(mean_absolute_error(test[answer], linear.predict(test[clues]))))

tree = HistGradientBoostingRegressor(random_state=42)
tree.fit(train[clues], train[answer])
print("Tree MAE:", round(mean_absolute_error(test[answer], tree.predict(test[clues]))))
# 6. Charts
import os
import matplotlib.pyplot as plt

os.makedirs("charts", exist_ok=True)
test["prediction"] = tree.predict(test[clues])

# Chart 1: the three scores
plt.bar(["Baseline", "Linear", "Tree"], [950, 860, 692])
plt.ylabel("Average error (MWh)")
plt.title("Forecast error in 2026 (lower is better)")
plt.savefig("charts/scores.png")
plt.close()

# Chart 2: one week with a holiday (Friday 1 May)
week = test[(test["time"] >= "2026-04-27") & (test["time"] < "2026-05-04")]
plt.figure(figsize=(11, 4))
plt.plot(week["time"], week[answer], label="Real")
plt.plot(week["time"], week["last_week"], label="Baseline")
plt.plot(week["time"], week["prediction"], label="Tree model")
plt.ylabel("Demand (MWh)")
plt.title("One week in 2026, with the 1 May holiday")
plt.legend()
plt.savefig("charts/week.png")
plt.close()
print("Charts saved")