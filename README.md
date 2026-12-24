# API-PH-HistDB

A REST API for the **Philippine Historical Database (PH-HistDB)**.

The Philippine Historical Database aims to provide accessible and organized historical quantitative data to support historians, researchers, and students in their research and academic endeavors.

This website was developed by **Lorenz Timothy Barco Ranera**.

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

**Example:**
```http
GET /datasets/example-dataset-id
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

## Repository

For the API's source code and development updates, visit the GitHub repository:

[API-PH-HistDB](https://github.com/lbranera/API-PH-HistDB)

---

*Philippine Historical Database (PH-HistDB)*

Developed by **Lorenz Timothy Barco Ranera**.