# API.PH-HistDB

This is an open-access REST API for the **Philippine Historical Database (PH-HistDB)**. It aims to provide accessible and organized historical quantitative data to support historians, researchers, and students in their research.

Developed by Asst. Prof. **Lorenz Timothy Barco Ranera** ([lbranera@up.edu.ph](mailto:lbranera@up.edu.ph)).

☕ [Buy me a coffee](https://buymeacoffee.com/lbranera)

## Base URL
🔗 https://api-ph-histdb-six.vercel.app


## Documentation
🔗 https://api-ph-histdb-six.vercel.app/docs


## API Endpoints

### 1. View all themes

Retrieve the list of all available themes.

**Endpoint:**
```http
GET /themes
```

**Full URL:**  
🔗 https://api-ph-histdb-six.vercel.app/themes

### 2. View all variables

Retrieve the list of all available variables.

**Endpoint:**
```http
GET /variables
```

**Full URL:**  
🔗 https://api-ph-histdb-six.vercel.app/variables

### 3. View all variables by theme

Retrieve the list of all variables by theme.

**Endpoint:**
```http
GET /variables/theme/{theme_id}
```

**Full URL:**  
🔗 https://api-ph-histdb-six.vercel.app/variables/theme/{theme_id}

### 4. Search all data based on search query

**Endpoint:**
```http
POST /search
```

**Request Body:**
| Parameter | Type | Required | Description |
|---|---|---|---|
| `theme_id` | integer | No | Filter data by theme; access `/themes` to retrieve the id |
| `variable_id` | integer | No | Filter data by variable; access `/variables` to retrieve the id |
| `geography_level` | integer | No | 0 - country, 1 - island group, 2 - province |
| `start_year` | integer | No | Filter data starting from this year |
| `end_year` | integer | No | Filter data up to this year |

**Full URL:**
🔗 https://api-ph-histdb-six.vercel.app/search

### 3. View all sources

Retrieve the list of all available sources in the database.

**Endpoint:**
```http
GET /sources
```

**Full URL:**  
🔗 https://api-ph-histdb-six.vercel.app/sources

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
    'theme_id': 1, # population and demography
    'variable_id': 1, # populaton
    'geography_level': 0, # country level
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