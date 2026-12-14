from pathlib import Path

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_DATA_PATH = PROJECT_ROOT / "data" / "raw" / "movies.csv"
REQUIRED_COLUMNS = {"movie_id", "title", "year", "genres", "keywords"}


def clean_movies(data: pd.DataFrame) -> pd.DataFrame:
    missing = REQUIRED_COLUMNS.difference(data.columns)
    if missing:
        raise ValueError(f"Faltan columnas obligatorias: {', '.join(sorted(missing))}")

    movies = data[list(REQUIRED_COLUMNS)].copy()
    movies["movie_id"] = pd.to_numeric(movies["movie_id"], errors="coerce")
    movies["year"] = pd.to_numeric(movies["year"], errors="coerce")
    movies["title"] = movies["title"].fillna("").astype(str).str.strip()
    movies["genres"] = movies["genres"].fillna("").astype(str).str.strip()
    movies["keywords"] = (
        movies["keywords"]
        .fillna("")
        .astype(str)
        .str.lower()
        .str.replace(r"\s+", " ", regex=True)
        .str.strip()
    )

    movies = movies.dropna(subset=["movie_id", "year"])
    movies = movies[
        movies["title"].ne("")
        & movies["genres"].ne("")
        & movies["keywords"].ne("")
    ]
    movies["movie_id"] = movies["movie_id"].astype(int)
    movies["year"] = movies["year"].astype(int)
    movies = movies.drop_duplicates(subset=["movie_id"], keep="first")
    movies = movies.drop_duplicates(subset=["title"], keep="first")
    movies["content"] = (
        movies["genres"].str.replace("|", " ", regex=False)
        + " "
        + movies["keywords"]
    )
    return movies.sort_values("title").reset_index(drop=True)


def load_movies(path: str | Path = DEFAULT_DATA_PATH) -> pd.DataFrame:
    source = pd.read_csv(path)
    return clean_movies(source)
