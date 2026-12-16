import pandas as pd

from functools import lru_cache

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from src.config import TOP_K, TFIDF_MAX_FEATURES
from src.data_access import load_books


# KREIRANJE NA TF-IDF MODELOT

@lru_cache(maxsize=1)
def load_tfidf_model():

    books = load_books()

    vectorizer = TfidfVectorizer(
        max_features=TFIDF_MAX_FEATURES
    )

    tfidf_matrix = vectorizer.fit_transform(
        books["text"]
    )

    return vectorizer, tfidf_matrix


# GENERIRANJE PREPORAKI

def recommend_books(query):

    query = query.strip().lower()

    if not query:
        return pd.DataFrame()

    # Vchituvanje na TF-IDF modelot
    vectorizer, tfidf_matrix = load_tfidf_model()

    # Pretvoranje na korisnichkiot vnes vo vektor
    query_vector = vectorizer.transform([query])

    # Presmetuvanje cosine similarity
    similarity_scores = cosine_similarity(
        query_vector,
        tfidf_matrix
    ).flatten()

    # Podgotovka na rezultatite
    results = load_books().copy()

    results["similarity_score"] = similarity_scores

    # Filtriranje na rezultatite
    recommendations = results[
        results["similarity_score"] > 0
    ]

    # Rangiranje na rezultatite
    recommendations = recommendations.sort_values(
        by="similarity_score",
        ascending=False
    )

    # Vrakjanje na najdobrite preporaki
    return recommendations[
        ["title", "author", "genre", "similarity_score"]
    ].head(TOP_K)