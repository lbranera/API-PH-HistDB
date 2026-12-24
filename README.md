# API.PH-HistDB

An open-access REST API for the **Philippine Historical Database (PH-HistDB)**. This aims to provide accessible and organized historical quantitative data to support historians, researchers, and students for research and academic use. 

This was developed by **Lorenz Timothy Barco Ranera** ([lbranera@up.edu.ph](mailto:lbranera@up.edu.ph)).
☕ [Buy me a coffee](https://buymeacoffee.com/lbranera)

## Base URL

```text
https://api-ph-histdb-six.vercel.app
```

## API Endpoints

### 1. Datasets

Retrieve the list of all available datasets.

**Endpoint:**
```http
GET /datasets
```

**Full URL:**  
https://api-ph-histdb-six.vercel.app/datasets

### 2. Retrieve a Specific Dataset

Retrieve an individual dataset using its unique `dataset_id`.

**Endpoint:**
```http
GET /datasets/{dataset_id}
```

Replace `{dataset_id}` with the ID of the dataset you want to retrieve.

**Full URL:**
```text
https://api-ph-histdb-six.vercel.app/datasets/{dataset_id}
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
```

## Technology

- Python
- FastAPI
- Vercel