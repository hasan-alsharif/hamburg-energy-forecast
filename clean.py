import pandas as pd 
import os

electricity = pd.read_csv("data/raw/consumption_50hertz.csv")
weather = pd.read_csv("data/raw/weather_hamburg.csv")

electricity["time"] = pd.to_datetime(electricity["time"], utc=True).dt.tz_convert("Europe/Berlin")
weather["time"] = pd.to_datetime(weather["time"], utc=True).dt.tz_convert("Europe/Berlin")

print(electricity.dtypes)
print(weather.dtypes)
# Part 3: drop empty rows
print("Rows before:", len(electricity))
print(electricity. isna().sum())

electricity = electricity. dropna()

print("Rows after:", len(electricity))
print("Weather rows before:", len(weather))
print(weather.isna().sum())

weather = weather.dropna()

print("Weather rows after:", len(weather))
# Part 4: merge electricity and weather by time
data = pd.merge(electricity, weather, on="time", how="inner")

print("Merged rows:", len(data))
print(data.head())
data = data.drop(columns=["timestamp_x", "timestamp_y"])
print(data.head())

# Part 5: sanity checks
print("Duplicate times:", data["time"].duplicated().sum())
print(data.describe())

os.makedirs("data/processed", exist_ok=True)
data.to_csv("data/processed/dataset.csv", index=False)
print("Saved rows:", len(data))