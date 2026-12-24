# API.PH-HistDB

This is an open-access REST API for the **Philippine Historical Database (PH-HistDB)**. It aims to provide accessible and organized historical quantitative data to support historians, researchers, and students in their research.

Developed by Asst. Prof. **Lorenz Timothy Barco Ranera** ([lbranera@up.edu.ph](mailto:lbranera@up.edu.ph)).

☕ [Buy me a coffee](https://buymeacoffee.com/lbranera)

## Base URL

```text
https://api-ph-histdb-six.vercel.app
```

## Documentation

```text
https://api-ph-histdb-six.vercel.app/docs
```

## API Endpoints

### 1. Variables

Retrieve the list of all available variables.

**Endpoint:**
```http
GET /variables
```

**Full URL:**  
https://api-ph-histdb-six.vercel.app/variables

### 2. Search all data based on search query

**Endpoint:**
```http
POST /search
```

**Request Body:**
| Parameter | Type | Required | Description |
|---|---|---|---|
| `variable_id` | integer | No | Access `/variables` to retrieve the id |
| `geography_level` | integer | No | 0 - country, 1 - island group, 2 - province |
| `start_year` | integer | No | Filter data starting from this year |
| `end_year` | integer | No | Filter data up to this year |

**Full URL:**
```text
https://api-ph-histdb-six.vercel.app/search
```

### 3. Sources

Retrieve the list of all available sources in the database.

**Endpoint:**
```http
GET /sources
```

**Full URL:**  
https://api-ph-histdb-six.vercel.app/sources

## Usage

You can access the API through any HTTP client, including `fetch`, Python's `requests` library, or tools such as Postman.

**Example using Python:**

```python
import requests

BASE_URL = "https://api-ph-histdb-six.vercel.app"

# Retrieve all datasets
response = requests.get(f"{BASE_URL}/datasets")
datasets = response.json()

# Retrieve all sources
response = requests.get(f"{BASE_URL}/sources")
sources = response.json()

# Search data
payload = {
    'variable_id': 0,
    'geography_level': 0,
    'start_year': 1903,
    'end_year': 1918,
}

response = requests.post(url, json=payload)
results = response.json()
```

## Technology

- Python
- FastAPI
- Vercel