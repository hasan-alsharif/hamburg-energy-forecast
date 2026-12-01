import time
import requests
import pandas as pd

BASE_URL = "https://www.smard.de/app/chart_data/410/50Hertz"

timestamps = requests.get(f"{BASE_URL}/index_hour.json").json()["timestamps"]

start = pd.Timestamp("2023-01-01", tz="Europe/Berlin")
start_ms = int(start.timestamp() * 1000)

weeks = []
for ts in timestamps:
    if ts >= start_ms:
        weeks.append(ts)

print("Weeks to fetch:", len(weeks))

frames = []
for week in weeks:
    url = f"{BASE_URL}/410_50Hertz_hour_{week}.json"
    series = requests.get(url).json()["series"]
    frames.append(pd.DataFrame(series, columns=["timestamp", "consumption_mwh"]))
    print("Fetched week", week)
    time.sleep(0.2)

df = pd.concat(frames, ignore_index=True)
df["time"] = pd.to_datetime(df["timestamp"], unit="ms", utc=True).dt.tz_convert("Europe/Berlin")

print(df.shape)
print(df.tail())

df.to_csv("data/raw/consumption_50hertz.csv", index=False)
print("Saved to data/raw/consumption_50hertz.csv")
print("Missing values:", df["consumption_mwh"].isna().sum())
print("Last real value at:", df.loc[df["consumption_mwh"].notna(), "time"].max())