import pandas as pd
import pytest

from src.data import clean_movies, load_movies


def test_catalog_has_at_least_thirty_records():
    movies = load_movies()
    assert len(movies) >= 30


def test_catalog_has_unique_ids_and_titles():
    movies = load_movies()
    assert movies["movie_id"].is_unique
    assert movies["title"].is_unique


def test_clean_movies_removes_duplicates_and_invalid_rows():
    raw = pd.DataFrame(
        [
            {"movie_id": 1, "title": " Film A ", "year": "2000", "genres": "Drama", "keywords": "family"},
            {"movie_id": 1, "title": "Film A duplicate", "year": "2001", "genres": "Drama", "keywords": "family"},
            {"movie_id": 2, "title": " ", "year": "2002", "genres": "Drama", "keywords": "family"},
            {"movie_id": 3, "title": "Film C", "year": "not-year", "genres": "Drama", "keywords": "family"},
        ]
    )
    movies = clean_movies(raw)
    assert len(movies) == 1
    assert movies.iloc[0]["title"] == "Film A"
    assert movies.iloc[0]["year"] == 2000
    assert movies.iloc[0]["content"]


def test_clean_movies_requires_expected_columns():
    with pytest.raises(ValueError, match="Faltan columnas"):
        clean_movies(pd.DataFrame({"title": ["Film A"]}))
