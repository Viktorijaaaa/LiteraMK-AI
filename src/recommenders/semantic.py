import pandas as pd

from functools import lru_cache

from src.config import (
    TOP_K,
    SEMANTIC_MODEL_NAME,
    TOP_CHUNKS_PER_BOOK
)

from src.data_access import (
    load_chunks,
    load_embeddings
)


# VCHITUVANJE NA SEMANTICHKIOT MODEL

@lru_cache(maxsize=1)
def load_semantic_model():

    from sentence_transformers import SentenceTransformer

    return SentenceTransformer(
        SEMANTIC_MODEL_NAME,
        device="cpu"
    )


# GENERIRANJE SEMANTICHKI PREPORAKI

def recommend_semantic(query):

    query = query.strip().lower()

    if not query:
        return pd.DataFrame()

    # Vchituvanje na podatocite i modelot
    chunks = load_chunks()
    book_embeddings = load_embeddings()
    model = load_semantic_model()

    # Pretvoranje na korisnichkiot vnes vo embedding
    query_embedding = model.encode(
        ["query: " + query],
        normalize_embeddings=True
    )

    # Presmetuvanje na semantichka slichnost
    scores = book_embeddings @ query_embedding[0]

    results = chunks.copy()

    results["similarity_score"] = scores

    # Rangiranje na tekstualnite delovi
    results = results.sort_values(
        by="similarity_score",
        ascending=False
    )

    # Izbor na najrelevantnite delovi od sekoja kniga
    top_chunks = results.groupby(
        "code",
        sort=False
    ).head(TOP_CHUNKS_PER_BOOK)

    # Prosechen rezultat za sekoja kniga
    book_results = top_chunks.groupby(
        ["code", "title", "author", "genre"],
        as_index=False
    )["similarity_score"].mean()

    # Rangiranje na knigite
    book_results = book_results.sort_values(
        by="similarity_score",
        ascending=False
    )

    return book_results[
        ["title", "author", "genre", "similarity_score"]
    ].head(TOP_K)