import pandas as pd

electricity = pd.read_csv("data/raw/consumption_50hertz.csv")
weather = pd.read_csv("data/raw/weather_hamburg.csv")

print(electricity.dtypes)
print(weather.dtypes)