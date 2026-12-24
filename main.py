import pandas as pd
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome to the API PH HistDB!"}

@app.get("/api/datasets")
def get_datasets():
    df = pd.read_csv("dataset.csv")
    result = df.astype(object).where(pd.notna(df), None).to_dict(orient='records')
    return result