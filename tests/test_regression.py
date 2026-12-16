import unittest
import pandas as pd

from src.config import PROJECT_ROOT, EMBEDDING_DIMENSION

from src.data_access import (
    load_books,
    load_chunks,
    load_embeddings,
    load_vocabulary
)

from src.recommenders.baseline import baseline_search
from src.recommenders.tfidf import recommend_books
from src.recommenders.semantic import recommend_semantic

from src.validation.query_validator import validate_query

from src.services.recommendation_service import (
    BASELINE,
    get_recommendations,
    RecommendationError
)


class TestProjectRegression(unittest.TestCase):

    # Proverka na podatocite

    def test_dataset(self):

        self.assertEqual(len(load_books()), 123)
        self.assertEqual(len(load_vocabulary()), 210055)

        self.assertEqual(
            load_embeddings().shape,
            (len(load_chunks()), EMBEDDING_DIMENSION)
        )


    # Proverka na validacija

    def test_validation(self):

        self.assertTrue(
            validate_query("љубов семејство")[0]
        )

        for query in ["", "фффффффф", "123456"]:

            with self.subTest(query=query):

                self.assertFalse(validate_query(query)[0])


    # Proverka na servisot

    def test_service(self):

        result = get_recommendations(
            "љубов семејство традиција",
            BASELINE
        )

        self.assertEqual(len(result.recommendations), 5)
        self.assertGreaterEqual(result.response_time, 0)

        with self.assertRaises(RecommendationError):

            get_recommendations("123456", BASELINE)


    # Sporedba so prethodnite rezultati

    def test_recommendation_rankings(self):

        path = (
            PROJECT_ROOT
            / "evaluation"
            / "results"
            / "all_models_comparison.csv"
        )

        previous = pd.read_csv(path)

        methods = {
            "Baseline": baseline_search,
            "Ranked Keyword Baseline": baseline_search,
            "TF-IDF": recommend_books,
            "Semantic": recommend_semantic,
            "Semantic Embeddings": recommend_semantic
        }

        columns = ["title", "author", "genre"]

        for (query, model), group in previous.groupby(
            ["query", "model"]
        ):

            with self.subTest(query=query, model=model):

                expected = group.sort_values("rank")

                actual = methods[model](query)

                self.assertEqual(
                    expected[columns].values.tolist(),
                    actual[columns].values.tolist()
                )


if __name__ == "__main__":

    unittest.main()