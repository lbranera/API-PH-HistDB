import pandas as pd
from fastapi import FastAPI, HTTPException
from schemas import SearchQuery

app = FastAPI()

def read_csv(file_path):
    df = pd.read_csv(file_path).astype(object)
    df = df.where(df.notna(), None)
    return df

def get_json(df):
    result = df.to_dict(orient='records')
    return result

''' API Endpoints '''

@app.get("/")
def home():
    return {
        "message": "Welcome to the API.PH-HistDB!",
        "version": 1.0,
        "author": "Lorenz Timothy Barco Ranera",
    }

@app.get("/themes", tags=["Themes"])
def get_themes():
    df = read_csv("./db/themes.csv")
    result = get_json(df)

    return {
        'size': len(result),
        'data': result
    }

@app.get("/variables", tags=["Variables"])
def get_variables():
    df = read_csv("./db/variables.csv")
    result = get_json(df)

    return {
        "size": len(result),
        "data": result
    }

@app.get("/variables/theme/{theme_id}", tags=["Variables"])
def get_variables_by_theme(theme_id: int):
    df = read_csv("./db/variables.csv")
    filtered_df = df[df["theme_id"] == theme_id]
    result = get_json(filtered_df)

    return {
        "size": len(result),
        "data": result,
    }

@app.get("/variables/{variable_id}", tags=["Variables"])
def get_variable(variable_id: int):
    df = read_csv("./db/variables.csv")
    filtered_df = df[df["id"] == variable_id]

    if filtered_df.empty:
        raise HTTPException(status_code=404, detail="Variable not found")

    result = get_json(filtered_df)
    return result[0]

@app.get("/sources", tags=["Sources"])
def get_sources():
    df = read_csv("./db/sources.csv")
    result = get_json(df)
    return {
        "size": len(result),
        "data": result
    }

@app.post("/search", tags=["Search"])
def search_data(search_query: SearchQuery):
    filtered_df = read_csv("./db/observations.csv")
    variables_df = read_csv("./db/variables.csv")

    # filter by theme id through the variables table
    if search_query.theme_id is not None:
        matching_variable_ids = variables_df.loc[
            variables_df["theme_id"] == search_query.theme_id, "id"
        ]
        filtered_df = filtered_df[filtered_df["variable_id"].isin(matching_variable_ids)]

    # filter by variable id
    if search_query.variable_id is not None:
        filtered_df = filtered_df[filtered_df["variable_id"] == search_query.variable_id]

    # filter by geography level
    if search_query.geography_level is not None:
        geography_df = read_csv("./db/geography.csv")
        geography_levels = geography_df.set_index("id")["level"].to_dict()
        matching_indexes = []

        for index, observation in filtered_df.iterrows():
            geography_id = observation["geography_id"]
            if (
                geography_id in geography_levels
                and geography_levels[geography_id] == search_query.geography_level
            ):
                matching_indexes.append(index)

        filtered_df = filtered_df.loc[matching_indexes]

    # filter by start year
    if search_query.start_year is not None:
        filtered_df = filtered_df[filtered_df["year"] >= search_query.start_year]

    #filter by end year
    if search_query.end_year is not None:
        filtered_df = filtered_df[filtered_df["year"] <= search_query.end_year]

    # add variable and geography dict in filtered df
    geography_df = read_csv("./db/geography.csv")

    variables_dict = variables_df.set_index("id").to_dict("index")
    geography_dict = geography_df.set_index("id").to_dict("index")

    filtered_df["variable"] = filtered_df["variable_id"].map(
        lambda x: {"id": x, **variables_dict.get(x, {})}
    )

    filtered_df["geography"] = filtered_df["geography_id"].map(
        lambda x: {"id": x, **geography_dict.get(x, {})}
    )

    # add citations and sources dict in filtered df
    citations_df = read_csv("./db/citations.csv")
    citations_dict = citations_df.set_index("id").to_dict("index")    
    sources_df = read_csv("./db/sources.csv")
    sources_dict = sources_df.set_index("id").to_dict("index")

    for citation_id, citation in citations_dict.items():
        source_id = citation.pop("source_id", None)
        citation.pop("source_slug")

        citation["source"] = (
            {"id": source_id, **sources_dict.get(source_id, {})}
            if source_id is not None
            else None
        )

    filtered_df["citation"] = filtered_df["citation_id"].map(
        lambda x: {"id": x, **citations_dict.get(x, {})}
    )

    filtered_df = filtered_df.drop(columns=["variable_id", "geography_id", "citation_id"])
    filtered_df = filtered_df.sort_values(by=["year"])
    result = get_json(filtered_df)

    return {
        "metadata": {
            "search_query": search_query,
            "size": len(result),
        },
        "data": result
    }

