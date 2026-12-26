import requests

url = "https://api.twelvedata.com/time_series"

params = {
    "symbol": "EUR/USD",
    "interval": "1min",
    "outputsize": 400,
    "timezone": "UTC",
    "apikey": "c1b967c154db4e88b93e9326ff0c6dcd"
}

response = requests.get(url, params=params)
data = response.json()

print("Status:", data.get("status"))
print("Records:", len(data.get("values", [])))
print("Message:", data.get("message"))