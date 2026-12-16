from dataclasses import dataclass
from time import perf_counter

import pandas as pd

from src.config import CHUNKS_PATH, EMBEDDINGS_PATH

from src.data_access import (
    load_books,
    load_chunks,
    load_embeddings
)

from src.validation.query_validator import validate_query

from src.recommenders.baseline import baseline_search

from src.recommenders.tfidf import (
    recommend_books,
    load_tfidf_model
)

from src.recommenders.semantic import (
    recommend_semantic,
    load_semantic_model
)


# DOSTAPNI METODI

BASELINE = "Ranked Keyword Baseline"
TFIDF = "TF-IDF + Cosine Similarity"
SEMANTIC = "Semantic Embeddings"

METHODS = [BASELINE, TFIDF, SEMANTIC]


# GRESHKI PRI GENERIRANJE PREPORAKI

class RecommendationError(Exception):
    pass


# STRUKTURA NA REZULTATOT

@dataclass
class RecommendationResult:

    recommendations: pd.DataFrame
    response_time: float


# GLAVEN SERVIS ZA PREPORAKI

def get_recommendations(
    interests,
    method,
    allow_unknown=False
):

    # Normalizacija na vnesot
    query = interests.replace(",", " ").strip()

    # Validacija na korisnichkiot vnes
    is_valid, message = validate_query(
        query,
        allow_unknown=allow_unknown
    )

    if not is_valid:

        raise RecommendationError(message)

    # Izbor i podgotovka na algoritam

    if method == BASELINE:

        load_books()

        recommend_function = baseline_search

    elif method == TFIDF:

        load_tfidf_model()

        recommend_function = recommend_books

    elif method == SEMANTIC:

        if not CHUNKS_PATH.exists() or not EMBEDDINGS_PATH.exists():

            raise RecommendationError(
                "Семантичкиот модел сè уште не е подготвен."
            )

        load_chunks()
        load_embeddings()
        load_semantic_model()

        recommend_function = recommend_semantic

    else:

        raise RecommendationError(
            "Избраниот метод не е поддржан."
        )

    # Merenje na vremeto bez pochetno vchituvanje

    start = perf_counter()

    recommendations = recommend_function(query)

    response_time = perf_counter() - start

    # Vrakjanje na rezultatot

    return RecommendationResult(
        recommendations=recommendations,
        response_time=response_time
    )