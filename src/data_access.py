import pandas as pd
import numpy as np

from functools import lru_cache

from src.config import (
    BOOKS_PATH,
    CHUNKS_PATH,
    EMBEDDINGS_PATH,
    VOCABULARY_PATH,
    EMBEDDING_DIMENSION
)


# VCITUVANJE NA LITERATURNITE DELA

@lru_cache(maxsize=1)
def load_books():

    return pd.read_csv(
        BOOKS_PATH,
        dtype={"code": str}
    )


# VCITUVANJE NA TEKSTUALNITE DELOVI

@lru_cache(maxsize=1)
def load_chunks():

    return pd.read_csv(
        CHUNKS_PATH,
        dtype={"code": str}
    )


# VCITUVANJE NA EMBEDDINGS

@lru_cache(maxsize=1)
def load_embeddings():

    embeddings = np.load(EMBEDDINGS_PATH)

    expected_shape = (
        len(load_chunks()),
        EMBEDDING_DIMENSION
    )

    if embeddings.shape != expected_shape:

        raise ValueError(
            "Embedding dimensions do not match the dataset."
        )

    return embeddings


# VCITUVANJE NA RECNIKOT

@lru_cache(maxsize=1)
def load_vocabulary():

    vocabulary_df = pd.read_csv(VOCABULARY_PATH)

    return frozenset(
        vocabulary_df["word"].dropna().astype(str)
    )