import requests

url = "https://www.smard.de/app/chart_data/410/50Hertz/index_hour.json"
response = requests.get(url)
data = response.json()

print("Number of weeks available:", len(data["timestamps"]))
