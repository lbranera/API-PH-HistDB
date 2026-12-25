import requests

url = "http://127.0.0.1:8000/search"

payload = {
    'theme_id': 1,
    'variable_id': 2,
    'geography_level': 0,
    'start_year': 1903,
    'end_year': 1903,
}

response = requests.post(url, json=payload)
print(response.json())