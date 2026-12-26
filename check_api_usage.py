import requests

API_KEY = "c1b967c154db4e88b93e9326ff0c6dcd"

url = "https://api.twelvedata.com/api_usage"

params = {
    "apikey": API_KEY
}

response = requests.get(url, params=params, timeout=20)
print(response.json())