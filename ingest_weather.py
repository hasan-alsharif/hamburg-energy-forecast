import requests
import pandas as pd

URL = "https://archive-api.open-meteo.com/v1/archive"

params = {
    "latitude": 53.55,
    "longitude": 9.99,
    "start_date": "2023-01-01",
    "end_date": pd.Timestamp.today().strftime("%Y-%m-%d"),
    "hourly": "temperature_2m",
    "timeformat": "unixtime",
}

data = requests.get(URL, params=params).json()
hourly = data["hourly"]

df = pd.DataFrame({
    "timestamp": hourly["time"],
    "temperature_c": hourly["temperature_2m"],
})
df["time"] = pd.to_datetime(df["timestamp"], unit="s", utc=True).dt.tz_convert("Europe/Berlin")

print(df.shape)
print(df.head())
print(df.tail())
print("Missing values:", df["temperature_c"].isna().sum())

df.to_csv("data/raw/weather_hamburg.csv", index=False)
print("Saved to data/raw/weather_hamburg.csv")