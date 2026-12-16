from src.data_access import (
    load_books,
    load_chunks,
    load_embeddings
)

from src.recommenders.tfidf import load_tfidf_model
from src.recommenders.semantic import load_semantic_model


def warm_up_recommenders(include_semantic=False):

    # Podgotovka na podatocite i TF-IDF modelot
    load_books()
    load_tfidf_model()

    # Podgotovka na semantichkiot model
    if include_semantic:

        load_chunks()
        load_embeddings()
        load_semantic_model()