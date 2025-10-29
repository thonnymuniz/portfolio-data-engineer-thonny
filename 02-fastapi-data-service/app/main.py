from fastapi import FastAPI, HTTPException, Query
from pathlib import Path
import pandas as pd

CURATED = Path(__file__).resolve().parents[2] / "01-etl-csv-to-parquet" / "data" / "curated"

app = FastAPI(title="Movies Data Service", version="0.1.0")

def load_parquet() -> pd.DataFrame:
    if not CURATED.exists():
        raise FileNotFoundError(f"Curated path not found: {CURATED}")
    parts = list(CURATED.glob("year=*/data.parquet"))
    if not parts:
        raise FileNotFoundError("No Parquet files found. Run the ETL first.")
    frames = [pd.read_parquet(p) for p in parts]
    # add 'year' from folder name
    dfs = []
    for p, df in zip(parts, frames):
        year_str = p.parent.name.split("=")[-1]
        df = df.copy()
        df['year'] = int(year_str)
        dfs.append(df)
    return pd.concat(dfs, ignore_index=True)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/movies")
def list_movies(year: int | None = Query(None), min_rating: float | None = Query(None)):
    try:
        df = load_parquet()
    except FileNotFoundError as e:
        raise HTTPException(status_code=500, detail=str(e))
    if year is not None:
        df = df[df['year'] == year]
    if min_rating is not None:
        df = df[df['rating'] >= min_rating]
    return df.to_dict(orient="records")
