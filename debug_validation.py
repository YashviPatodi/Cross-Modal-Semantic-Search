import requests
import json

url = "http://localhost:8000/analyze"

def test_request(payload, label):
    print(f"\n--- Testing: {label} ---")
    try:
        response = requests.post(url, json=payload)
        print(f"Status Code: {response.status_code}")
        if response.status_code != 200:
            print(f"Error Detail: {response.json().get('detail')}")
        else:
            print("Success!")
    except Exception as e:
        print(f"Request failed: {e}")

# Test with default values seen in App.jsx
test_request({
    "tickers": ["AAPL", "MSFT", "GOOGL", "AMZN", "TSLA"],
    "start_date": "2024-01-01",
    "end_date": "2025-01-01",
    "risk_free_rate": 0.02,
    "manual_weights": None
}, "Default values")

# Test with manual_weights as None (explicitly)
test_request({
    "tickers": ["AAPL", "MSFT"],
    "start_date": "2023-01-01",
    "end_date": "2023-12-31",
    "risk_free_rate": 0.02,
    "manual_weights": None
}, "None manual_weights")

# Test with manual_weights as empty list (should probably be allowed or None)
test_request({
    "tickers": ["AAPL", "MSFT"],
    "start_date": "2023-01-01",
    "end_date": "2023-12-31",
    "risk_free_rate": 0.02,
    "manual_weights": []
}, "Empty manual_weights")
