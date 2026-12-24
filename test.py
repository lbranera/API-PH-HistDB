import requests

url = "http://127.0.0.1:8000/search"

payload = {
    'geography_level': 2,
    'start_year': 1900,
    'end_year': 1910,
}

response = requests.post(url, json=payload)
print(response.json())