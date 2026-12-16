import pandas as pd
import time

# Gi importirame dvata metoda
from src.recommenders.baseline import baseline_search
from src.recommenders.tfidf import recommend_books

from evaluation.warmup import warm_up_recommenders

warm_up_recommenders(include_semantic=False)

# Gi vchituvame test prashanjata
queries = pd.read_csv("evaluation/results/evaluation_queries.csv")

# Lista za zachuvuvanje na rezultatite
comparison_results = []

# Go testirame sekoe prebaruvanje
for query in queries["query"]:

    print("\n" + "=" * 70)
    print("QUERY:", query)

    # Gi definirame dvata metoda
    models = {
        "Baseline": baseline_search,
        "TF-IDF": recommend_books
    }

    for model_name, search_function in models.items():

        # Go merime vremeto na izvrshuvanje
        start = time.perf_counter()

        results = search_function(query)

        elapsed = time.perf_counter() - start

        print("\nMODEL:", model_name)
        print("Results:", len(results))
        print(f"Response time: {elapsed:.4f} seconds")

        print(results.to_string(index=False))

        # Go zachuvuvame sekoj rezultat
        for rank, (_, row) in enumerate(
            results.iterrows(), start=1
        ):

            comparison_results.append({
                "query": query,
                "model": model_name,
                "rank": rank,
                "title": row["title"],
                "author": row["author"],
                "genre": row["genre"],
                "response_time": elapsed,
                "relevant": ""
            })

# Gi pretvorame rezultatite vo tabela
comparison_df = pd.DataFrame(comparison_results)

# Gi zachuvuvame vo CSV fajl
comparison_df.to_csv(
    "evaluation/results/model_comparison.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\n===== COMPARISON COMPLETED =====")
print("Total recommendations:", len(comparison_df))
print("Results saved to evaluation/results/model_comparison.csv")