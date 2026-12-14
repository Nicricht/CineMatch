import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class ContentRecommender:
    def __init__(self, movies: pd.DataFrame):
        if movies.empty:
            raise ValueError("El catálogo no contiene películas para recomendar.")

        self.movies = movies.reset_index(drop=True).copy()
        self.vectorizer = TfidfVectorizer(
            strip_accents="unicode",
            ngram_range=(1, 2),
            min_df=1,
        )
        self.matrix = self.vectorizer.fit_transform(self.movies["content"])
        self.similarity_matrix = cosine_similarity(self.matrix)
        self.title_to_index = {
            title: index for index, title in enumerate(self.movies["title"])
        }

    def recommend(
        self,
        title: str,
        genres: list[str] | None = None,
        min_year: int | None = None,
        max_year: int | None = None,
        min_similarity: float = 0.0,
        limit: int = 5,
    ) -> pd.DataFrame:
        if title not in self.title_to_index:
            raise ValueError(f"No se encontró la película: {title}")

        reference_index = self.title_to_index[title]
        results = self.movies.copy()
        results["similarity"] = self.similarity_matrix[reference_index]
        results = results[results["title"] != title]

        if genres:
            selected = set(genres)
            results = results[
                results["genres"].apply(
                    lambda value: bool(selected.intersection(value.split("|")))
                )
            ]

        if min_year is not None:
            results = results[results["year"] >= min_year]
        if max_year is not None:
            results = results[results["year"] <= max_year]

        results = results[results["similarity"] >= min_similarity]
        results = results.sort_values(
            ["similarity", "year", "title"],
            ascending=[False, False, True],
        )
        results["similarity_pct"] = (results["similarity"] * 100).round(1)
        return results.head(max(1, int(limit))).reset_index(drop=True)
