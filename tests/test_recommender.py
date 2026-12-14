from src.data import load_movies
from src.recommender import ContentRecommender


def test_recommendations_exclude_reference_and_are_ordered():
    movies = load_movies()
    recommender = ContentRecommender(movies)
    results = recommender.recommend("Toy Story", limit=8)

    assert not results.empty
    assert "Toy Story" not in results["title"].tolist()
    assert results["similarity"].is_monotonic_decreasing
    assert len(results) <= 8


def test_recommendations_respect_year_and_genre_filters():
    movies = load_movies()
    recommender = ContentRecommender(movies)
    results = recommender.recommend(
        "Toy Story",
        genres=["Animation"],
        min_year=2000,
        max_year=2020,
        limit=10,
    )

    assert all(results["year"].between(2000, 2020))
    assert all("Animation" in value.split("|") for value in results["genres"])


def test_unknown_reference_is_rejected():
    recommender = ContentRecommender(load_movies())
    try:
        recommender.recommend("Unknown Film")
    except ValueError as error:
        assert "No se encontró" in str(error)
    else:
        raise AssertionError("Se esperaba ValueError")
