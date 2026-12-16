import pandas as pd

from src.config import TOP_K
from src.data_access import load_books


def baseline_search(query):

    # Normalizacija na korisnichkiot vnes
    query = query.strip().lower()

    if not query:
        return pd.DataFrame()

    # Vchituvanje na podatocite
    results = load_books().copy()

    # Izvlekuvanje na unikatni kluchni zborovi
    keywords = list(dict.fromkeys(query.split()))

    results["baseline_score"] = 0

    # Broenje na sovpadnati kluchni zborovi
    for keyword in keywords:

        matches = results["text"].str.contains(
            keyword,
            case=False,
            regex=False,
            na=False
        )

        results["baseline_score"] += matches.astype(int)

    # Otstranuvanje na nerelevantni rezultati
    results = results[results["baseline_score"] > 0]

    # Rangiranje na rezultatite
    results = results.sort_values(
        by="baseline_score",
        ascending=False,
        kind="stable"
    )

    # Vrakjanje na najdobrite preporaki
    return results[
        ["title", "author", "genre", "baseline_score"]
    ].head(TOP_K)