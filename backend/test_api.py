import requests
import json

url = "http://localhost:8000/analyze"
data = {
    "tickers": ["AAPL", "MSFT"],
    "start_date": "2023-01-01",
    "end_date": "2023-12-31"
}

try:
    response = requests.post(url, json=data)
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.text}")
except Exception as e:
    print(f"Error: {e}")
