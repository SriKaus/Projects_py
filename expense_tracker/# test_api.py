# test_api.py
import requests

response = requests.get("http://127.0.0.1:5000/expenses")
print(response.status_code)
print(response.text)
