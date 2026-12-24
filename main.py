import pandas as pd
from fastapi import FastAPI

app = FastAPI()

def read_csv(file_path):
    df = pd.read_csv(file_path).astype(object)
    df = df.where(df.notna(), None)
    return df

def get_json(df):
    result = df.to_dict(orient='records')
    return result

@app.get("/")
def home():
    return {
        "message": "Welcome to the API PH HistDB!",
        "version": 1.0,
        "author": "Lorenz Timothy Barco Ranera",
    }

@app.get("/datasets")
def get_datasets():
    df = read_csv("dataset.csv")
    result = get_json(df)

    return {
        "size": len(result),
        "data": result
    }

@app.get("/datasets/{dataset_id}")
def get_dataset(dataset_id: int):
    df = read_csv("dataset.csv")
    dataset = df[df["id"] == dataset_id].iloc[0]

    df = read_csv("observation.csv")
    observations_df = df[df["dataset_id"] == dataset_id]

    geography_df = read_csv("geography.csv")
    geography_dict = geography_df.set_index("id").to_dict("index")
    observations_df["geography"] = observations_df["geography_id"].map(
        lambda x: {"id": x, **geography_dict.get(x, {})}
    )

    citations_df = read_csv("citations.csv")
    citations_dict = citations_df.set_index("id").to_dict("index")
    
    sources_df = read_csv("sources.csv")
    sources_dict = sources_df.set_index("id").to_dict("index")

    for citation_id, citation in citations_dict.items():
        source_id = citation.get("source_id")

        citation["source"] = (
            {"id": source_id, **sources_dict.get(source_id, {})}
            if source_id is not None
            else None
        )

    observations_df["citation"] = observations_df["citation_id"].map(
        lambda x: {"id": x, **citations_dict.get(x, {})}
    )

    observations_df = observations_df.drop(columns=["dataset_id", "geography_id", "citation_id"])
    result = get_json(observations_df)

    return {
        "metadata": {
            "dataset_id": dataset_id,
            "dataset_name": dataset["name"],
            "size": len(result),
            "years": sorted(observations_df["year"].unique().tolist()),
        },
        "data": result,
    }

@app.get("/sources")
def get_sources():
    df = read_csv("sources.csv")
    result = get_json(df)
    return {
        "size": len(result),
        "data": result
    }