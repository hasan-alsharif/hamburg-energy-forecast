import requests
import pandas as pd
index_url = "https://www.smard.de/app/chart_data/410/50Hertz/index_hour.json"
timestamps = requests.get(index_url).json()["timestamps"]

week = timestamps[-2]
print("Week starts at timestamp:", week)

data_url = f"https://www.smard.de/app/chart_data/410/50Hertz/410_50Hertz_hour_{week}.json"
week_data = requests.get(data_url).json()

series = week_data["series"]
print("Number of hours:", len(series))
print("First 3 hours:", series[:3])
df = pd.DataFrame(series, columns=["timestamp", "consumption_mwh"])

df["time"] = pd.to_datetime(df["timestamp"], unit="ms", utc=True).dt.tz_convert("Europe/Berlin")

print(df.head())
print(df["consumption_mwh"].describe())